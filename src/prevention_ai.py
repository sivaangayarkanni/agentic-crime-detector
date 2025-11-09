import pandas as pd
from data_pipeline import CrimeDataPipeline
from category_risk_model import CategoryRiskAnalyzer

class CrimePreventionAI:
    def __init__(self):
        self.pipeline = CrimeDataPipeline()
        self.analyzer = CategoryRiskAnalyzer()
        
        self.prevention_strategies = {
            'womens_safety': [
                "Deploy women-only patrol units during evening hours",
                "Install emergency SOS buttons in public areas",
                "Launch self-defense training programs",
                "Improve street lighting in vulnerable areas"
            ],
            'property_crime': [
                "Increase CCTV coverage in commercial areas",
                "Deploy undercover officers in theft-prone zones",
                "Launch community watch programs",
                "Install smart alarm systems in residential areas"
            ],
            'fraud_financial': [
                "Conduct digital literacy workshops",
                "Set up cyber crime reporting centers",
                "Launch awareness campaigns about online scams",
                "Deploy AI-powered fraud detection systems"
            ],
            'police_justice': [
                "Implement police body cameras",
                "Set up citizen complaint portals",
                "Fast-track court proceedings",
                "Establish police accountability committees"
            ]
        }
    
    def generate_prevention_plan(self, area, year=None):
        # Case-insensitive area matching
        area_lower = area.lower().strip()
        data = pd.read_csv(self.pipeline.data_dir + '/merged_crime_features.csv')

        # Find matching area
        available_areas = data['area'].unique()
        matched_area = None
        for avail_area in available_areas:
            if avail_area.lower().strip() == area_lower:
                matched_area = avail_area
                break

        if matched_area is None:
            return {
                "error": "Area not found",
                "priority_actions": [],
                "resource_allocation": {},
                "timeline": {}
            }

        # Get profile for matched area
        profile = self.analyzer.get_area_risk_profile(matched_area, year)

        if not profile:
            return {
                "error": "Area data not available",
                "priority_actions": [],
                "resource_allocation": {},
                "timeline": {}
            }

        plan = {
            'area': matched_area,
            'year': year or 'Current',
            'priority_actions': [],
            'resource_allocation': {},
            'timeline': {},
            'estimated_cost': 0,
            'success_probability': 0
        }

        # Identify high-risk categories
        high_risk_categories = []
        medium_risk_categories = []
        for category, data in profile['categories'].items():
            if 'High Risk' in data['risk_level']:
                high_risk_categories.append(category)
            elif 'Medium Risk' in data['risk_level']:
                medium_risk_categories.append(category)

        # Generate targeted recommendations for high-risk categories
        for category in high_risk_categories:
            strategies = self.prevention_strategies.get(category, [])
            plan['priority_actions'].extend(strategies[:2])  # Top 2 strategies
            plan['resource_allocation'][category] = 'HIGH'
            plan['timeline'][category] = '0-3 months'
            plan['estimated_cost'] += 500000  # ₹5 lakh per high-risk category
            plan['success_probability'] += 0.3

        # Add medium risk categories
        for category in medium_risk_categories:
            strategies = self.prevention_strategies.get(category, [])
            plan['priority_actions'].extend(strategies[:1])  # Top 1 strategy
            plan['resource_allocation'][category] = 'MEDIUM'
            plan['timeline'][category] = '3-6 months'
            plan['estimated_cost'] += 200000  # ₹2 lakh per medium-risk category
            plan['success_probability'] += 0.15

        # Ensure minimum success probability
        plan['success_probability'] = max(0.1, min(1.0, plan['success_probability']))

        return plan
    
    def calculate_prevention_impact(self, area, strategies):
        # Simulate impact of prevention strategies
        impact_scores = {
            'womens_safety': 0.25,
            'property_crime': 0.30,
            'fraud_financial': 0.20,
            'police_justice': 0.15
        }
        
        total_impact = 0
        for strategy in strategies:
            for category, score in impact_scores.items():
                if category.replace('_', ' ') in strategy.lower():
                    total_impact += score
        
        return {
            'estimated_crime_reduction': f"{total_impact * 100:.1f}%",
            'implementation_cost': 'MEDIUM' if total_impact > 0.5 else 'LOW',
            'success_probability': 'HIGH' if total_impact > 0.4 else 'MEDIUM'
        }
    
    def generate_resource_optimization(self):
        data = pd.read_csv(self.pipeline.data_dir + '/merged_crime_features.csv')
        
        # Calculate resource needs by area
        crime_cols = [col for col in data.columns if col.endswith('_total')]
        data['total_crimes'] = data[crime_cols].sum(axis=1)
        
        # Resource allocation formula
        data['police_needed'] = (data['total_crimes'] / 100).round()
        data['budget_needed'] = data['total_crimes'] * 1000  # $1000 per crime
        
        resource_plan = data.nlargest(10, 'total_crimes')[['area', 'total_crimes', 'police_needed', 'budget_needed']]
        
        return resource_plan

if __name__ == "__main__":
    prevention_ai = CrimePreventionAI()
    
    # Generate prevention plan for Delhi
    plan = prevention_ai.generate_prevention_plan("Delhi", 2021)
    print("Prevention Plan for Delhi:")
    print(f"Priority Actions: {plan['priority_actions']}")
    print(f"Resource Allocation: {plan['resource_allocation']}")
    
    # Calculate impact
    impact = prevention_ai.calculate_prevention_impact("Delhi", plan['priority_actions'])
    print(f"Expected Impact: {impact}")
    
    # Resource optimization
    resources = prevention_ai.generate_resource_optimization()
    print(f"\nResource Optimization:")
    print(resources.head())