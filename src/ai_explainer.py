import pandas as pd
import numpy as np
import os
from data_pipeline import CrimeDataPipeline
from category_risk_model import CategoryRiskAnalyzer

try:
    import openai
    OPENAI_AVAILABLE = True
except ImportError:
    OPENAI_AVAILABLE = False

class CrimeAIExplainer:
    def __init__(self, openai_api_key=None):
        self.pipeline = CrimeDataPipeline()
        self.analyzer = CategoryRiskAnalyzer()
        
        # Initialize OpenAI if available
        if openai_api_key and OPENAI_AVAILABLE:
            openai.api_key = openai_api_key
            self.use_openai = True
        else:
            self.use_openai = False
        
        # Load data
        try:
            self.data = pd.read_csv(self.pipeline.data_dir + '/merged_crime_features.csv')
            self.risk_data = self.analyzer.analyze_risks()
        except:
            self.data = None
            self.risk_data = None
    
    def get_area_context(self, area_name, year=None):
        if self.risk_data is None:
            return "Data not available"
        
        area_data = self.risk_data[self.risk_data['area'] == area_name]
        if year:
            area_data = area_data[area_data['year'] == year]
        
        if area_data.empty:
            return f"No data found for {area_name}"
        
        area_info = area_data.iloc[0]
        
        context = f"""
        Area: {area_name}
        Year: {area_info.get('year', 'N/A')}
        
        Risk Scores:
        - Women's Safety: {area_info.get('womens_safety_score', 0):.0f} ({area_info.get('womens_safety_risk', 'N/A')})
        - Property Crime: {area_info.get('property_crime_score', 0):.0f} ({area_info.get('property_crime_risk', 'N/A')})
        - Fraud/Financial: {area_info.get('fraud_financial_score', 0):.0f} ({area_info.get('fraud_financial_risk', 'N/A')})
        - Police/Justice: {area_info.get('police_justice_score', 0):.0f} ({area_info.get('police_justice_risk', 'N/A')})
        
        Crime Categories:
        - Rape Victims: {area_info.get('20_Victims_of_rape_total', 0):.0f}
        - Property Theft: {area_info.get('10_Property_stolen_and_recovered_total', 0):.0f}
        - Auto Theft: {area_info.get('30_Auto_theft_total', 0):.0f}
        - Fraud Cases: {area_info.get('31_Serious_fraud_total', 0):.0f}
        - Police Complaints: {area_info.get('25_Complaints_against_police_total', 0):.0f}
        """
        
        return context
    
    def rule_based_response(self, question, context):
        question_lower = question.lower()
        
        if "why" in question_lower and "high risk" in question_lower:
            return self._explain_high_risk(context)
        elif "contribute" in question_lower or "most" in question_lower:
            return self._explain_contributors(context)
        elif "reduce" in question_lower or "measures" in question_lower:
            return self._suggest_measures(context)
        elif "compare" in question_lower:
            return self._compare_areas(context)
        else:
            return "I can help explain crime risks. Try asking: 'Why is [area] high risk?' or 'What contributes to [area]'s crime?'"
    
    def _explain_high_risk(self, context):
        lines = context.strip().split('\n')
        area = lines[1].split(': ')[1]
        
        high_risks = []
        for line in lines:
            if 'High Risk' in line:
                category = line.split(':')[0].strip('- ')
                high_risks.append(category)
        
        if high_risks:
            return f"{area} is classified as high risk due to elevated levels in: {', '.join(high_risks)}. These categories exceed safety thresholds and require immediate attention."
        else:
            return f"{area} shows manageable risk levels across all categories."
    
    def _explain_contributors(self, context):
        lines = context.strip().split('\n')
        area = lines[1].split(': ')[1]
        
        # Extract scores
        scores = {}
        for line in lines:
            if 'Victims:' in line or 'Theft:' in line or 'Cases:' in line or 'Complaints:' in line:
                parts = line.split(':')
                category = parts[0].strip('- ')
                score = float(parts[1].strip())
                scores[category] = score
        
        if scores:
            top_contributor = max(scores, key=scores.get)
            return f"In {area}, {top_contributor} contributes most to crime risk with {scores[top_contributor]:.0f} cases. This is the primary area requiring intervention."
        else:
            return f"Unable to identify specific contributors for {area}."
    
    def _suggest_measures(self, context):
        lines = context.strip().split('\n')
        area = lines[1].split(': ')[1]
        
        suggestions = []
        for line in lines:
            if 'High Risk' in line:
                if "Women's Safety" in line:
                    suggestions.append("• Increase women's safety patrols and awareness programs")
                elif "Property Crime" in line:
                    suggestions.append("• Enhance security systems and community watch programs")
                elif "Fraud" in line:
                    suggestions.append("• Launch financial literacy and fraud prevention campaigns")
                elif "Police" in line:
                    suggestions.append("• Implement police accountability reforms and expedite trials")
        
        if suggestions:
            return f"To reduce crime risk in {area}:\n" + "\n".join(suggestions)
        else:
            return f"{area} shows good risk management. Continue current prevention strategies."
    
    def ask_question(self, question, area=None, year=None):
        if self.data is None:
            return "Crime data not available. Please ensure data pipeline is running."
        
        # Get context for the area
        if area:
            context = self.get_area_context(area, year)
        else:
            context = "General crime data analysis"
        
        # Use OpenAI if available, otherwise rule-based
        if self.use_openai:
            try:
                prompt = f"""
                You are a crime data analyst. Based on the following crime data context, answer the user's question clearly and concisely.
                
                Context: {context}
                
                Question: {question}
                
                Answer:
                """
                
                response = openai.ChatCompletion.create(
                    model="gpt-3.5-turbo",
                    messages=[{"role": "user", "content": prompt}],
                    max_tokens=200,
                    temperature=0.7
                )
                return response.choices[0].message.content
            except:
                return self.rule_based_response(question, context)
        else:
            return self.rule_based_response(question, context)
    
    def get_insights(self, area, year=None):
        context = self.get_area_context(area, year)
        
        insights = []
        
        # Risk level insight
        if "High Risk" in context:
            insights.append(f"⚠️ {area} has high-risk categories requiring immediate attention")
        
        # Top contributor insight
        area_data = self.risk_data[self.risk_data['area'] == area]
        if not area_data.empty:
            area_info = area_data.iloc[0]
            scores = {
                'Women Safety': area_info.get('womens_safety_score', 0),
                'Property Crime': area_info.get('property_crime_score', 0),
                'Fraud': area_info.get('fraud_financial_score', 0),
                'Police Issues': area_info.get('police_justice_score', 0)
            }
            
            top_category = max(scores, key=scores.get)
            insights.append(f"📊 {top_category} is the highest risk category in {area}")
        
        return insights

if __name__ == "__main__":
    # Demo usage
    explainer = CrimeAIExplainer()
    
    # Test questions
    questions = [
        "Why is Delhi classified as High Risk?",
        "Which crimes contribute most to Mumbai's risk?",
        "What measures could reduce fraud risk in Maharashtra?"
    ]
    
    for question in questions:
        print(f"Q: {question}")
        answer = explainer.ask_question(question, area="Delhi")
        print(f"A: {answer}\n")