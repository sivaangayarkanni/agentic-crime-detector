import pandas as pd
import numpy as np
import re
from data_pipeline import CrimeDataPipeline

class CrimeDataAgent:
    def __init__(self):
        self.pipeline = CrimeDataPipeline()
        self.data = None
        self.load_data()
        
    def load_data(self):
        try:
            self.data = pd.read_csv(self.pipeline.data_dir + '/merged_crime_features.csv')
            print(f"Loaded crime data: {self.data.shape}")
        except:
            print("Crime data not found. Run data_pipeline.py first.")
    
    def parse_query(self, question):
        """Parse natural language query into data operations"""
        question_lower = question.lower()
        
        # Extract location
        location = None
        for area in self.data['area'].unique():
            if area.lower() in question_lower:
                location = area
                break
        
        # Extract year
        year = None
        year_match = re.search(r'\b(20\d{2})\b', question)
        if year_match:
            year = int(year_match.group(1))
        
        # Extract crime type
        crime_type = None
        crime_mapping = {
            'auto theft': '30_Auto_theft_total',
            'theft': '10_Property_stolen_and_recovered_total',
            'rape': '20_Victims_of_rape_total',
            'fraud': '31_Serious_fraud_total',
            'murder': '32_Murder_victim_age_sex_total',
            'women crime': '42_Cases_under_crime_against_women_total',
            'police complaint': '25_Complaints_against_police_total'
        }
        
        for key, col in crime_mapping.items():
            if key in question_lower:
                crime_type = col
                break
        
        # Extract operation
        operation = 'info'
        if 'highest' in question_lower or 'maximum' in question_lower:
            operation = 'max'
        elif 'lowest' in question_lower or 'minimum' in question_lower:
            operation = 'min'
        elif 'rise' in question_lower or 'increase' in question_lower:
            operation = 'increase'
        elif 'decrease' in question_lower or 'drop' in question_lower:
            operation = 'decrease'
        elif 'compare' in question_lower:
            operation = 'compare'
        elif 'trend' in question_lower:
            operation = 'trend'
        
        return {
            'location': location,
            'year': year,
            'crime_type': crime_type,
            'operation': operation,
            'original_question': question
        }
    
    def execute_query(self, parsed_query):
        """Execute the parsed query on data"""
        if self.data is None:
            return "Data not available"
        
        df = self.data.copy()
        location = parsed_query['location']
        year = parsed_query['year']
        crime_type = parsed_query['crime_type']
        operation = parsed_query['operation']
        
        # Filter by year if specified
        if year:
            df = df[df['year'] == year]
            if df.empty:
                return f"No data available for {year}"
        
        # Filter by location if specified
        if location:
            df = df[df['area'] == location]
            if df.empty:
                return f"No data available for {location}"
        
        # Execute operation
        if operation == 'max':
            if crime_type:
                result = df.loc[df[crime_type].idxmax()]
                return f"Highest {crime_type.replace('_', ' ')}: {result['area']} with {result[crime_type]:.0f} cases in {result['year']}"
            else:
                # Calculate total crimes
                crime_cols = [col for col in df.columns if col.endswith('_total')]
                df['total_crimes'] = df[crime_cols].sum(axis=1)
                result = df.loc[df['total_crimes'].idxmax()]
                return f"Highest total crimes: {result['area']} with {result['total_crimes']:.0f} cases in {result['year']}"
        
        elif operation == 'min':
            if crime_type:
                result = df.loc[df[crime_type].idxmin()]
                return f"Lowest {crime_type.replace('_', ' ')}: {result['area']} with {result[crime_type]:.0f} cases in {result['year']}"
            else:
                crime_cols = [col for col in df.columns if col.endswith('_total')]
                df['total_crimes'] = df[crime_cols].sum(axis=1)
                result = df.loc[df['total_crimes'].idxmin()]
                return f"Lowest total crimes: {result['area']} with {result['total_crimes']:.0f} cases in {result['year']}"
        
        elif operation == 'increase':
            if crime_type and len(df) >= 2:
                df_sorted = df.sort_values('year')
                df_sorted['change'] = df_sorted.groupby('area')[crime_type].pct_change()
                max_increase = df_sorted.loc[df_sorted['change'].idxmax()]
                return f"Highest increase in {crime_type.replace('_', ' ')}: {max_increase['area']} with {max_increase['change']*100:.1f}% increase"
            else:
                return "Need multiple years of data to calculate increases"
        
        elif operation == 'trend':
            if crime_type:
                trend_data = df.groupby('year')[crime_type].sum().reset_index()
                if len(trend_data) >= 2:
                    trend = "increasing" if trend_data[crime_type].iloc[-1] > trend_data[crime_type].iloc[0] else "decreasing"
                    return f"{crime_type.replace('_', ' ')} trend: {trend} from {trend_data[crime_type].iloc[0]:.0f} to {trend_data[crime_type].iloc[-1]:.0f}"
                else:
                    return "Insufficient data for trend analysis"
        
        elif operation == 'info':
            if location and crime_type:
                if not df.empty:
                    value = df[crime_type].iloc[0]
                    return f"{crime_type.replace('_', ' ')} in {location}: {value:.0f} cases"
                else:
                    return f"No data found for {location}"
            elif location:
                crime_cols = [col for col in df.columns if col.endswith('_total')]
                total = df[crime_cols].sum().sum()
                return f"Total crimes in {location}: {total:.0f} cases"
        
        return "Could not process the query. Try asking about specific areas, years, or crime types."
    
    def ask(self, question):
        """Main interface for asking questions"""
        parsed = self.parse_query(question)
        result = self.execute_query(parsed)
        
        return {
            'question': question,
            'answer': result,
            'parsed_query': parsed
        }
    
    def get_suggestions(self):
        """Get sample questions user can ask"""
        return [
            "Which area had the highest auto theft in 2021?",
            "What is the trend of rape cases from 2018 to 2021?",
            "Which district had the highest rise in fraud cases?",
            "Compare total crimes between Delhi and Mumbai",
            "What are the total crimes in Maharashtra in 2020?",
            "Which area has the lowest police complaints?"
        ]

if __name__ == "__main__":
    agent = CrimeDataAgent()
    
    # Test queries
    test_questions = [
        "Which area had the highest auto theft in 2021?",
        "What is the trend of fraud cases?",
        "Which district had the highest total crimes?",
        "What are the total crimes in Delhi?"
    ]
    
    print("Crime Data Agent - Test Queries:")
    print("=" * 50)
    
    for question in test_questions:
        result = agent.ask(question)
        print(f"Q: {question}")
        print(f"A: {result['answer']}")
        print(f"Parsed: {result['parsed_query']}")
        print("-" * 30)