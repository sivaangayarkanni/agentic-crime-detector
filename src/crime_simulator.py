import pandas as pd
import numpy as np
from data_pipeline import CrimeDataPipeline

class CrimeSimulator:
    def __init__(self):
        self.pipeline = CrimeDataPipeline()
        self.data = pd.read_csv(self.pipeline.data_dir + '/merged_crime_features.csv')
    
    def simulate_intervention_impact(self, area, intervention_type, intensity=0.5):
        area_data = self.data[self.data['area'] == area].copy()
        
        if area_data.empty:
            return {"error": "Area not found"}
        
        # Define intervention effects
        intervention_effects = {
            'increased_police': {
                '10_Property_stolen_and_recovered_total': -0.3,
                '30_Auto_theft_total': -0.4,
                '20_Victims_of_rape_total': -0.2
            },
            'cctv_installation': {
                '10_Property_stolen_and_recovered_total': -0.5,
                '30_Auto_theft_total': -0.6,
                '31_Serious_fraud_total': -0.1
            },
            'community_programs': {
                '20_Victims_of_rape_total': -0.3,
                '42_Cases_under_crime_against_women_total': -0.4,
                '25_Complaints_against_police_total': -0.2
            },
            'economic_development': {
                '10_Property_stolen_and_recovered_total': -0.4,
                '31_Serious_fraud_total': -0.3,
                '30_Auto_theft_total': -0.2
            }
        }
        
        effects = intervention_effects.get(intervention_type, {})
        
        # Apply intervention effects
        simulated_data = area_data.copy()
        for crime_type, reduction in effects.items():
            if crime_type in simulated_data.columns:
                current_value = simulated_data[crime_type].iloc[-1]
                new_value = current_value * (1 + reduction * intensity)
                simulated_data.loc[simulated_data.index[-1], crime_type] = max(0, new_value)
        
        # Calculate total impact
        crime_cols = [col for col in simulated_data.columns if col.endswith('_total')]
        original_total = area_data[crime_cols].sum(axis=1).iloc[-1]
        simulated_total = simulated_data[crime_cols].sum(axis=1).iloc[-1]
        
        impact = {
            'area': area,
            'intervention': intervention_type,
            'intensity': intensity,
            'original_crimes': original_total,
            'simulated_crimes': simulated_total,
            'reduction_percentage': ((original_total - simulated_total) / original_total) * 100,
            'cost_estimate': self.estimate_intervention_cost(intervention_type, intensity),
            'implementation_time': self.estimate_implementation_time(intervention_type)
        }
        
        return impact
    
    def estimate_intervention_cost(self, intervention_type, intensity):
        # Base costs in USD (will be converted to INR in dashboard)
        base_costs = {
            'increased_police': 1200000,  # ₹10 Cr equivalent
            'cctv_installation': 600000,  # ₹5 Cr equivalent
            'community_programs': 240000,  # ₹2 Cr equivalent
            'economic_development': 2400000  # ₹20 Cr equivalent
        }
        
        return base_costs.get(intervention_type, 600000) * intensity
    
    def estimate_implementation_time(self, intervention_type):
        times = {
            'increased_police': '3-6 months',
            'cctv_installation': '6-12 months',
            'community_programs': '1-3 months',
            'economic_development': '12-24 months'
        }
        
        return times.get(intervention_type, '6-12 months')
    
    def run_scenario_analysis(self, area, scenarios):
        results = []
        
        for scenario in scenarios:
            impact = self.simulate_intervention_impact(
                area, 
                scenario['intervention'], 
                scenario.get('intensity', 0.5)
            )
            results.append(impact)
        
        # Rank by effectiveness
        results.sort(key=lambda x: x['reduction_percentage'], reverse=True)
        
        return results
    
    def optimize_intervention_mix(self, area, budget=1000000):
        interventions = ['increased_police', 'cctv_installation', 'community_programs', 'economic_development']
        
        best_combination = None
        best_impact = 0
        
        # Try different combinations within budget
        for i1 in [0, 0.3, 0.7, 1.0]:
            for i2 in [0, 0.3, 0.7, 1.0]:
                for i3 in [0, 0.3, 0.7, 1.0]:
                    for i4 in [0, 0.3, 0.7, 1.0]:
                        total_cost = (
                            self.estimate_intervention_cost(interventions[0], i1) +
                            self.estimate_intervention_cost(interventions[1], i2) +
                            self.estimate_intervention_cost(interventions[2], i3) +
                            self.estimate_intervention_cost(interventions[3], i4)
                        )
                        
                        if total_cost <= budget:
                            # Calculate combined impact (simplified)
                            combined_impact = (i1 * 0.25 + i2 * 0.35 + i3 * 0.20 + i4 * 0.30) * 100
                            
                            if combined_impact > best_impact:
                                best_impact = combined_impact
                                best_combination = {
                                    'interventions': dict(zip(interventions, [i1, i2, i3, i4])),
                                    'total_cost': total_cost,
                                    'expected_reduction': combined_impact
                                }
        
        return best_combination

if __name__ == "__main__":
    simulator = CrimeSimulator()
    
    # Test intervention simulation
    impact = simulator.simulate_intervention_impact("Delhi", "increased_police", 0.7)
    print(f"Intervention Impact: {impact['reduction_percentage']:.1f}% crime reduction")
    
    # Test scenario analysis
    scenarios = [
        {'intervention': 'increased_police', 'intensity': 0.8},
        {'intervention': 'cctv_installation', 'intensity': 0.6},
        {'intervention': 'community_programs', 'intensity': 0.9}
    ]
    
    results = simulator.run_scenario_analysis("Mumbai", scenarios)
    print(f"\nBest intervention: {results[0]['intervention']} - {results[0]['reduction_percentage']:.1f}% reduction")
    
    # Optimize intervention mix
    optimal = simulator.optimize_intervention_mix("Bangalore", 1500000)
    print(f"\nOptimal intervention mix: {optimal['expected_reduction']:.1f}% reduction for ${optimal['total_cost']:,}")