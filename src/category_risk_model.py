import pandas as pd
import numpy as np
from sklearn.preprocessing import LabelEncoder
import joblib
from data_pipeline import CrimeDataPipeline

class CategoryRiskAnalyzer:
    def __init__(self):
        self.pipeline = CrimeDataPipeline()
        self.risk_categories = {
            'womens_safety': [
                '20_Victims_of_rape_total',
                '42_Cases_under_crime_against_women_total',
                '43_Arrests_under_crime_against_women_total',
                '39_Specific_purpose_of_kidnapping_and_abduction_total'
            ],
            'property_crime': [
                '10_Property_stolen_and_recovered_total',
                '30_Auto_theft_total'
            ],
            'fraud_financial': [
                '31_Serious_fraud_total'
            ],
            'police_justice': [
                '25_Complaints_against_police_total',
                '35_Human_rights_violation_by_police_total',
                '40_01_Custodial_death_person_remanded_total',
                '40_02_Custodial_death_person_not_remanded_total',
                '40_03_Custodial_death_during_production_total',
                '40_04_Custodial_death_during_hospitalization_or_treatment_total',
                '40_05_Custodial_death_others_total',
                '28_Trial_of_violent_crimes_by_courts_total',
                '29_Period_of_trials_by_courts_total'
            ]
        }
        
        # Risk thresholds for each category (adjusted for actual data scale)
        self.risk_thresholds = {
            'womens_safety': {'low': 10000, 'medium': 50000},
            'property_crime': {'low': 1000000, 'medium': 5000000},
            'fraud_financial': {'low': 100, 'medium': 1000},
            'police_justice': {'low': 1000, 'medium': 5000}
        }
    
    def get_risk_level(self, score, category):
        thresholds = self.risk_thresholds[category]
        if score < thresholds['low']:
            return "🟢 Low Risk", "green"
        elif score < thresholds['medium']:
            return "🟡 Medium Risk", "orange"
        else:
            return "🔴 High Risk", "red"
    
    def calculate_category_scores(self, data):
        # Calculate scores for each risk category
        for category, columns in self.risk_categories.items():
            # Find available columns
            available_cols = [col for col in columns if col in data.columns]
            if available_cols:
                data[f'{category}_score'] = data[available_cols].sum(axis=1)
            else:
                data[f'{category}_score'] = 0
        
        return data
    
    def analyze_risks(self, year=None):
        # Load data
        data = pd.read_csv(self.pipeline.data_dir + '/merged_crime_features.csv')
        
        if year:
            data = data[data['year'] == year]
        
        # Calculate category scores
        data = self.calculate_category_scores(data)
        
        # Add risk levels for each category
        for category in self.risk_categories.keys():
            score_col = f'{category}_score'
            risk_col = f'{category}_risk'
            data[risk_col] = data[score_col].apply(
                lambda x: self.get_risk_level(x, category)[0]
            )
        
        return data
    
    def generate_risk_report(self, year=None):
        data = self.analyze_risks(year)
        
        print(f"Category-Specific Risk Analysis {f'for {year}' if year else ''}")
        print("=" * 60)
        
        # Overall statistics
        for category in self.risk_categories.keys():
            score_col = f'{category}_score'
            risk_col = f'{category}_risk'
            
            print(f"\n{category.replace('_', ' ').title()} Risk:")
            print("-" * 40)
            
            # Risk distribution
            risk_counts = data[risk_col].value_counts()
            total_areas = len(data)
            
            for risk_level in ["Low Risk", "Medium Risk", "High Risk"]:
                count = risk_counts.get(risk_level, 0)
                percentage = (count / total_areas) * 100 if total_areas > 0 else 0
                print(f"{risk_level}: {count} areas ({percentage:.1f}%)")
            
            # Top 5 highest risk areas
            top_areas = data.nlargest(5, score_col)[['area', score_col, risk_col]]
            print(f"\nTop 5 Highest Risk Areas:")
            for _, row in top_areas.iterrows():
                print(f"  {row['area']}: {row[score_col]:.0f} - {row[risk_col]}")
        
        return data
    
    def get_area_risk_profile(self, area_name, year=None):
        data = self.analyze_risks(year)
        area_data = data[data['area'] == area_name]
        
        if area_data.empty:
            return None
        
        area_data = area_data.iloc[0]
        
        profile = {
            'area': area_name,
            'year': area_data['year'] if 'year' in area_data else 'All Years',
            'categories': {}
        }
        
        for category in self.risk_categories.keys():
            score_col = f'{category}_score'
            risk_col = f'{category}_risk'
            
            profile['categories'][category] = {
                'score': area_data[score_col],
                'risk_level': area_data[risk_col],
                'color': self.get_risk_level(area_data[score_col], category)[1]
            }
        
        return profile
    
    def compare_areas(self, areas, year=None):
        data = self.analyze_risks(year)
        
        comparison = []
        for area in areas:
            profile = self.get_area_risk_profile(area, year)
            if profile:
                comparison.append(profile)
        
        return comparison
    
    def get_recommendations(self, area_name, year=None):
        profile = self.get_area_risk_profile(area_name, year)
        
        if not profile:
            return []
        
        recommendations = []
        
        for category, data in profile['categories'].items():
            if "High Risk" in data['risk_level']:
                if category == 'womens_safety':
                    recommendations.append("🚨 Implement women's safety programs and increase police patrolling")
                elif category == 'property_crime':
                    recommendations.append("🏠 Enhance security measures and community watch programs")
                elif category == 'fraud_financial':
                    recommendations.append("💰 Increase financial literacy and fraud awareness campaigns")
                elif category == 'police_justice':
                    recommendations.append("⚖️ Reform police accountability and expedite court proceedings")
        
        return recommendations

if __name__ == "__main__":
    analyzer = CategoryRiskAnalyzer()
    
    # Generate comprehensive risk report
    data = analyzer.generate_risk_report(2021)
    
    # Example area analysis
    print(f"\n" + "="*60)
    print("Sample Area Risk Profile:")
    
    sample_areas = ["Delhi", "Maharashtra", "Uttar Pradesh"]
    for area in sample_areas:
        profile = analyzer.get_area_risk_profile(area, 2021)
        if profile:
            print(f"\n{area}:")
            for category, cat_data in profile['categories'].items():
                print(f"  {category.replace('_', ' ').title()}: {cat_data['score']:.0f} - {cat_data['risk_level']}")
            
            # Get recommendations
            recommendations = analyzer.get_recommendations(area, 2021)
            if recommendations:
                print("  Recommendations:")
                for rec in recommendations:
                    print(f"    • {rec}")