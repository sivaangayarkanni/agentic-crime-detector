import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from data_pipeline import CrimeDataPipeline
from category_risk_model import CategoryRiskAnalyzer
from alerting_system import CrimeAlertingSystem

class AgenticPreventionAI:
    def __init__(self):
        self.pipeline = CrimeDataPipeline()
        self.analyzer = CategoryRiskAnalyzer()
        self.alerting = CrimeAlertingSystem()
        
        # Agentic capabilities
        self.memory = {}  # Store past decisions and outcomes
        self.learning_rate = 0.1
        self.confidence_threshold = 0.7
        self.intervention_history = {}
        
        # Dynamic strategy database
        self.strategy_effectiveness = {
            'womens_safety': {
                'patrol_increase': {'effectiveness': 0.8, 'cost': 100000, 'time': 30},
                'lighting_improvement': {'effectiveness': 0.6, 'cost': 50000, 'time': 60},
                'self_defense_training': {'effectiveness': 0.4, 'cost': 20000, 'time': 90},
                'emergency_buttons': {'effectiveness': 0.7, 'cost': 80000, 'time': 45}
            },
            'property_crime': {
                'cctv_deployment': {'effectiveness': 0.9, 'cost': 150000, 'time': 90},
                'community_watch': {'effectiveness': 0.5, 'cost': 10000, 'time': 30},
                'security_upgrades': {'effectiveness': 0.7, 'cost': 120000, 'time': 60},
                'undercover_operations': {'effectiveness': 0.8, 'cost': 80000, 'time': 15}
            },
            'fraud_financial': {
                'awareness_campaigns': {'effectiveness': 0.6, 'cost': 30000, 'time': 45},
                'cyber_units': {'effectiveness': 0.9, 'cost': 200000, 'time': 120},
                'banking_partnerships': {'effectiveness': 0.7, 'cost': 50000, 'time': 60},
                'ai_detection_systems': {'effectiveness': 0.85, 'cost': 180000, 'time': 90}
            },
            'police_justice': {
                'body_cameras': {'effectiveness': 0.6, 'cost': 70000, 'time': 30},
                'training_programs': {'effectiveness': 0.5, 'cost': 40000, 'time': 90},
                'fast_track_courts': {'effectiveness': 0.8, 'cost': 300000, 'time': 180},
                'accountability_systems': {'effectiveness': 0.7, 'cost': 100000, 'time': 120}
            }
        }
    
    def autonomous_threat_assessment(self, area, year=None):
        """Autonomously assess threats and prioritize interventions"""
        profile = self.analyzer.get_area_risk_profile(area, year)
        
        if not profile:
            return self._create_default_assessment(area)
        
        # Calculate threat scores
        threat_scores = {}
        for category, data in profile['categories'].items():
            score = data['score']
            risk_level = data['risk_level']
            
            # Agentic scoring with context awareness
            if 'High Risk' in risk_level:
                threat_scores[category] = score * 1.5
            elif 'Medium Risk' in risk_level:
                threat_scores[category] = score * 1.0
            else:
                threat_scores[category] = score * 0.5
        
        # Autonomous decision making
        priority_categories = sorted(threat_scores.items(), key=lambda x: x[1], reverse=True)
        
        assessment = {
            'area': area,
            'timestamp': datetime.now(),
            'threat_level': self._calculate_overall_threat(threat_scores),
            'priority_categories': priority_categories[:3],
            'confidence': self._calculate_confidence(profile),
            'urgency': self._determine_urgency(threat_scores)
        }
        
        return assessment
    
    def intelligent_strategy_selection(self, assessment, budget=500000, timeline_days=90):
        """Intelligently select optimal intervention strategies"""
        strategies = []
        remaining_budget = budget
        
        for category, threat_score in assessment['priority_categories']:
            if remaining_budget <= 0:
                break
                
            # Get available strategies for this category
            available_strategies = self.strategy_effectiveness.get(category, {})
            
            # Agentic strategy evaluation
            best_strategy = None
            best_score = 0
            
            for strategy_name, strategy_data in available_strategies.items():
                if strategy_data['cost'] <= remaining_budget and strategy_data['time'] <= timeline_days:
                    # Calculate strategy score with learning
                    effectiveness = self._get_learned_effectiveness(category, strategy_name)
                    cost_efficiency = effectiveness / (strategy_data['cost'] / 10000)
                    time_efficiency = effectiveness / (strategy_data['time'] / 30)
                    
                    # Agentic scoring considers past performance
                    strategy_score = (effectiveness * 0.5 + cost_efficiency * 0.3 + time_efficiency * 0.2)
                    
                    if strategy_score > best_score:
                        best_score = strategy_score
                        best_strategy = {
                            'category': category,
                            'strategy': strategy_name,
                            'effectiveness': effectiveness,
                            'cost': strategy_data['cost'],
                            'timeline': strategy_data['time'],
                            'confidence': self._calculate_strategy_confidence(category, strategy_name)
                        }
            
            if best_strategy:
                strategies.append(best_strategy)
                remaining_budget -= best_strategy['cost']
        
        return {
            'strategies': strategies,
            'total_cost': budget - remaining_budget,
            'expected_impact': self._calculate_combined_impact(strategies),
            'implementation_plan': self._create_implementation_plan(strategies)
        }
    
    def adaptive_monitoring(self, area, intervention_id):
        """Continuously monitor and adapt interventions"""
        # Simulate real-time monitoring
        current_data = self._get_current_crime_data(area)
        baseline_data = self._get_baseline_data(area)
        
        # Calculate intervention effectiveness
        effectiveness = self._measure_effectiveness(current_data, baseline_data)
        
        # Agentic adaptation
        if effectiveness < 0.3:  # Poor performance
            adaptation = self._suggest_adaptations(intervention_id, 'poor')
        elif effectiveness < 0.6:  # Moderate performance
            adaptation = self._suggest_adaptations(intervention_id, 'moderate')
        else:  # Good performance
            adaptation = self._suggest_adaptations(intervention_id, 'good')
        
        # Update learning memory
        self._update_memory(intervention_id, effectiveness)
        
        return {
            'intervention_id': intervention_id,
            'effectiveness': effectiveness,
            'adaptation_needed': adaptation['needed'],
            'recommendations': adaptation['recommendations'],
            'confidence': adaptation['confidence']
        }
    
    def autonomous_alert_generation(self, area):
        """Generate intelligent alerts based on autonomous analysis"""
        assessment = self.autonomous_threat_assessment(area)
        
        if assessment['threat_level'] == 'CRITICAL':
            alert = {
                'type': 'IMMEDIATE_ACTION',
                'message': f"CRITICAL: {area} requires immediate intervention",
                'actions': ['Deploy emergency response', 'Increase patrol units'],
                'timeline': 'Within 24 hours'
            }
            # Autonomously send alert
            self._send_autonomous_alert(alert)
            
        elif assessment['threat_level'] == 'HIGH':
            alert = {
                'type': 'URGENT_PLANNING',
                'message': f"HIGH RISK: {area} needs strategic intervention",
                'actions': ['Develop intervention plan', 'Allocate resources'],
                'timeline': 'Within 7 days'
            }
        else:
            alert = {
                'type': 'MONITORING',
                'message': f"NORMAL: {area} under routine monitoring",
                'actions': ['Continue surveillance'],
                'timeline': 'Ongoing'
            }
            
        return alert
    
    def learn_from_outcomes(self, intervention_id, actual_outcome):
        """Learn from intervention outcomes to improve future decisions"""
        if intervention_id in self.intervention_history:
            intervention = self.intervention_history[intervention_id]
            predicted_outcome = intervention.get('predicted_effectiveness', 0.5)
            
            # Calculate learning adjustment
            error = actual_outcome - predicted_outcome
            adjustment = error * self.learning_rate
            
            # Update strategy effectiveness
            category = intervention['category']
            strategy = intervention['strategy']
            
            if category in self.strategy_effectiveness:
                if strategy in self.strategy_effectiveness[category]:
                    current_eff = self.strategy_effectiveness[category][strategy]['effectiveness']
                    new_eff = max(0.1, min(1.0, current_eff + adjustment))
                    self.strategy_effectiveness[category][strategy]['effectiveness'] = new_eff
            
            # Store learning
            self.memory[intervention_id] = {
                'predicted': predicted_outcome,
                'actual': actual_outcome,
                'adjustment': adjustment,
                'timestamp': datetime.now(),
                'category': category,
                'strategy': strategy
            }
    
    def _get_learned_effectiveness(self, category, strategy):
        """Get effectiveness adjusted by learning"""
        base_effectiveness = self.strategy_effectiveness[category][strategy]['effectiveness']
        
        # Apply learning adjustments from similar past interventions
        similar_interventions = [
            mem for mem in self.memory.values() 
            if mem.get('category') == category and mem.get('strategy') == strategy
        ]
        
        if similar_interventions:
            avg_adjustment = np.mean([mem['adjustment'] for mem in similar_interventions])
            return max(0.1, min(1.0, base_effectiveness + avg_adjustment))
        
        return base_effectiveness
    
    def _calculate_overall_threat(self, threat_scores):
        """Calculate overall threat level"""
        max_threat = max(threat_scores.values()) if threat_scores else 0
        
        if max_threat > 2000:
            return 'CRITICAL'
        elif max_threat > 1000:
            return 'HIGH'
        elif max_threat > 500:
            return 'MEDIUM'
        else:
            return 'LOW'
    
    def _calculate_confidence(self, profile):
        """Calculate confidence in assessment"""
        # Simple confidence based on data completeness
        categories_with_data = sum(1 for cat in profile['categories'].values() if cat['score'] > 0)
        return min(1.0, categories_with_data / 4)
    
    def _determine_urgency(self, threat_scores):
        """Determine intervention urgency"""
        max_threat = max(threat_scores.values()) if threat_scores else 0
        
        if max_threat > 1500:
            return 'IMMEDIATE'
        elif max_threat > 800:
            return 'URGENT'
        else:
            return 'PLANNED'
    
    def _create_default_assessment(self, area):
        """Create default assessment when no data available"""
        return {
            'area': area,
            'timestamp': datetime.now(),
            'threat_level': 'UNKNOWN',
            'priority_categories': [],
            'confidence': 0.1,
            'urgency': 'PLANNED'
        }
    
    def _calculate_combined_impact(self, strategies):
        """Calculate combined impact of multiple strategies"""
        if not strategies:
            return 0
        
        combined_effectiveness = 1.0
        for strategy in strategies:
            combined_effectiveness *= (1 - strategy['effectiveness'])
        
        return 1 - combined_effectiveness
    
    def _create_implementation_plan(self, strategies):
        """Create detailed implementation plan"""
        plan = []
        current_date = datetime.now()
        
        for i, strategy in enumerate(strategies):
            start_date = current_date + timedelta(days=i*7)
            end_date = start_date + timedelta(days=strategy['timeline'])
            
            plan.append({
                'phase': i + 1,
                'strategy': strategy['strategy'],
                'start_date': start_date.strftime('%Y-%m-%d'),
                'end_date': end_date.strftime('%Y-%m-%d'),
                'cost': strategy['cost'],
                'expected_impact': strategy['effectiveness']
            })
        
        return plan
    
    def _get_current_crime_data(self, area):
        """Get current crime data for monitoring"""
        try:
            data = pd.read_csv(self.pipeline.data_dir + '/merged_crime_features.csv')
            area_data = data[data['area'] == area]
            return area_data.iloc[-1] if not area_data.empty else None
        except:
            return None
    
    def _get_baseline_data(self, area):
        """Get baseline data for comparison"""
        try:
            data = pd.read_csv(self.pipeline.data_dir + '/merged_crime_features.csv')
            area_data = data[data['area'] == area]
            return area_data.iloc[0] if not area_data.empty else None
        except:
            return None
    
    def _measure_effectiveness(self, current_data, baseline_data):
        """Measure intervention effectiveness"""
        if current_data is None or baseline_data is None:
            return 0.5  # Default effectiveness
        
        # Simple effectiveness calculation
        crime_cols = [col for col in current_data.index if col.endswith('_total')]
        if not crime_cols:
            return 0.5
        
        current_total = sum(current_data[col] for col in crime_cols if pd.notna(current_data[col]))
        baseline_total = sum(baseline_data[col] for col in crime_cols if pd.notna(baseline_data[col]))
        
        if baseline_total == 0:
            return 0.5
        
        reduction = (baseline_total - current_total) / baseline_total
        return max(0, min(1, reduction))
    
    def _suggest_adaptations(self, intervention_id, performance):
        """Suggest adaptations based on performance"""
        adaptations = {
            'poor': {
                'needed': True,
                'recommendations': ['Increase intervention intensity', 'Add complementary strategies', 'Reallocate resources'],
                'confidence': 0.8
            },
            'moderate': {
                'needed': True,
                'recommendations': ['Fine-tune current approach', 'Monitor closely', 'Consider minor adjustments'],
                'confidence': 0.6
            },
            'good': {
                'needed': False,
                'recommendations': ['Continue current strategy', 'Document best practices', 'Consider scaling'],
                'confidence': 0.9
            }
        }
        
        return adaptations.get(performance, adaptations['moderate'])
    
    def _update_memory(self, intervention_id, effectiveness):
        """Update learning memory"""
        self.memory[intervention_id] = {
            'effectiveness': effectiveness,
            'timestamp': datetime.now(),
            'learned': True
        }
    
    def _calculate_strategy_confidence(self, category, strategy):
        """Calculate confidence in strategy selection"""
        base_confidence = 0.7
        
        # Adjust based on past performance
        similar_memories = [mem for mem in self.memory.values() 
                          if mem.get('category') == category and mem.get('strategy') == strategy]
        
        if similar_memories:
            avg_effectiveness = np.mean([mem.get('effectiveness', 0.5) for mem in similar_memories])
            confidence_adjustment = (avg_effectiveness - 0.5) * 0.4
            return max(0.1, min(1.0, base_confidence + confidence_adjustment))
        
        return base_confidence
    
    def _send_autonomous_alert(self, alert):
        """Autonomously send critical alerts"""
        try:
            # Use existing alerting system
            self.alerting.send_all_alerts()
            print(f"AUTONOMOUS ALERT SENT: {alert['message']}")
        except:
            print(f"Alert generation failed for: {alert['message']}")

if __name__ == "__main__":
    # Demo agentic AI
    agentic_ai = AgenticPreventionAI()
    
    print("=== AGENTIC CRIME PREVENTION AI ===")
    
    # Autonomous threat assessment
    assessment = agentic_ai.autonomous_threat_assessment("Delhi", 2021)
    print(f"Threat Level: {assessment['threat_level']}")
    print(f"Confidence: {assessment['confidence']:.2f}")
    
    # Intelligent strategy selection
    strategy_plan = agentic_ai.intelligent_strategy_selection(assessment, budget=300000)
    print(f"Selected {len(strategy_plan['strategies'])} strategies")
    print(f"Expected Impact: {strategy_plan['expected_impact']:.2f}")
    
    # Autonomous alert
    alert = agentic_ai.autonomous_alert_generation("Mumbai")
    print(f"Alert Generated: {alert.get('type', 'None')}")