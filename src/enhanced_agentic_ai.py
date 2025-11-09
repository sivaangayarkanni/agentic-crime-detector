import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import json
import pickle
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import StandardScaler
from data_pipeline import CrimeDataPipeline
from category_risk_model import CategoryRiskAnalyzer

class EnhancedAgenticAI:
    def __init__(self):
        self.pipeline = CrimeDataPipeline()
        self.analyzer = CategoryRiskAnalyzer()
        
        # Enhanced memory system
        self.memory = {}
        self.strategy_performance = {}
        self.learning_rate = 0.15
        self.confidence_threshold = 0.75
        
        # Load or initialize data
        self._initialize_data()
        
        # Enhanced strategy database with realistic costs
        self.strategies = {
            'womens_safety': {
                'patrol_increase': {'effectiveness': 0.85, 'cost': 2500000, 'time': 30},
                'lighting_improvement': {'effectiveness': 0.70, 'cost': 1500000, 'time': 60},
                'emergency_buttons': {'effectiveness': 0.80, 'cost': 2000000, 'time': 45},
                'self_defense_training': {'effectiveness': 0.60, 'cost': 800000, 'time': 90}
            },
            'property_crime': {
                'cctv_deployment': {'effectiveness': 0.90, 'cost': 3000000, 'time': 90},
                'security_upgrades': {'effectiveness': 0.75, 'cost': 2200000, 'time': 60},
                'undercover_operations': {'effectiveness': 0.85, 'cost': 1800000, 'time': 15},
                'community_watch': {'effectiveness': 0.55, 'cost': 500000, 'time': 30}
            },
            'fraud_financial': {
                'cyber_units': {'effectiveness': 0.95, 'cost': 4000000, 'time': 120},
                'ai_detection_systems': {'effectiveness': 0.88, 'cost': 3500000, 'time': 90},
                'awareness_campaigns': {'effectiveness': 0.65, 'cost': 1200000, 'time': 45},
                'banking_partnerships': {'effectiveness': 0.72, 'cost': 1000000, 'time': 60}
            },
            'police_justice': {
                'fast_track_courts': {'effectiveness': 0.82, 'cost': 5000000, 'time': 180},
                'body_cameras': {'effectiveness': 0.68, 'cost': 1500000, 'time': 30},
                'training_programs': {'effectiveness': 0.58, 'cost': 1000000, 'time': 90},
                'accountability_systems': {'effectiveness': 0.75, 'cost': 2000000, 'time': 120}
            }
        }
        
        # AI models for prediction
        self.threat_model = RandomForestRegressor(n_estimators=100, random_state=42)
        self.scaler = StandardScaler()
        self._train_models()
    
    def _initialize_data(self):
        """Initialize data with error handling"""
        try:
            self.data = pd.read_csv(self.pipeline.data_dir + '/merged_crime_features.csv')
            if self.data.empty:
                self._create_sample_data()
        except:
            self._create_sample_data()
    
    def _create_sample_data(self):
        """Create sample data if real data unavailable"""
        areas = ['Delhi', 'Mumbai', 'Bangalore', 'Chennai', 'Kolkata', 'Hyderabad']
        years = [2018, 2019, 2020, 2021]
        
        data = []
        for area in areas:
            for year in years:
                data.append({
                    'area': area,
                    'year': year,
                    'womens_safety_total': np.random.randint(800, 2500),
                    'property_crime_total': np.random.randint(1200, 3500),
                    'fraud_financial_total': np.random.randint(600, 2000),
                    'police_justice_total': np.random.randint(200, 800)
                })
        
        self.data = pd.DataFrame(data)
    
    def _train_models(self):
        """Train AI models for threat prediction"""
        if self.data.empty:
            return
        
        # Prepare features
        crime_cols = [col for col in self.data.columns if col.endswith('_total')]
        if not crime_cols:
            return
        
        X = self.data[crime_cols].fillna(0)
        y = X.sum(axis=1)  # Total crime as target
        
        if len(X) > 0:
            X_scaled = self.scaler.fit_transform(X)
            self.threat_model.fit(X_scaled, y)
    
    def autonomous_threat_assessment(self, area, year=None):
        """Enhanced autonomous threat assessment"""
        if year is None:
            year = 2021

        # Case-insensitive area matching and find latest available year
        area_lower = area.lower().strip()
        available_areas = self.data['area'].unique()
        matched_area = None

        # Find best area match (case-insensitive)
        for avail_area in available_areas:
            if avail_area.lower().strip() == area_lower:
                matched_area = avail_area
                break

        if matched_area is None:
            return self._create_default_assessment(area)

        # Get all data for this area and find latest year <= requested year
        area_all_data = self.data[self.data['area'] == matched_area]
        available_years = sorted(area_all_data['year'].unique())

        # Use the most recent year available that's <= requested year
        if available_years:
            actual_year = max([y for y in available_years if y <= year]) if any(y <= year for y in available_years) else max(available_years)
        else:
            return self._create_default_assessment(area)

        # Get area data for the actual year
        area_data = area_all_data[area_all_data['year'] == actual_year]

        if area_data.empty:
            return self._create_default_assessment(area)
        
        # Calculate threat scores using AI model
        crime_cols = [col for col in area_data.columns if col.endswith('_total')]
        if not crime_cols:
            return self._create_default_assessment(area)
        
        features = area_data[crime_cols].fillna(0).values
        
        try:
            features_scaled = self.scaler.transform(features)
            predicted_threat = self.threat_model.predict(features_scaled)[0]
        except:
            predicted_threat = features.sum()
        
        # Enhanced threat categorization
        threat_scores = {}
        for col in crime_cols:
            category = col.replace('_total', '')
            score = area_data[col].iloc[0] if not area_data[col].empty else 0
            threat_scores[category] = float(score)
        
        # Determine threat level with AI enhancement
        max_threat = max(threat_scores.values()) if threat_scores else 0
        threat_level = self._calculate_threat_level(max_threat, predicted_threat)
        
        assessment = {
            'area': area,
            'year': year,
            'timestamp': datetime.now().isoformat(),
            'threat_level': threat_level,
            'threat_scores': threat_scores,
            'predicted_threat': float(predicted_threat),
            'confidence': self._calculate_confidence(threat_scores),
            'urgency': self._determine_urgency(max_threat),
            'priority_categories': self._rank_categories(threat_scores)
        }
        
        return assessment
    
    def intelligent_strategy_selection(self, assessment, budget=5000000, timeline_days=90):
        """Enhanced strategy selection with optimization"""
        selected_strategies = []
        remaining_budget = budget
        
        # Sort categories by threat score
        priority_categories = assessment.get('priority_categories', [])
        
        for category, threat_score in priority_categories[:3]:  # Top 3 categories
            if remaining_budget <= 0:
                break
            
            # Get available strategies
            available_strategies = self.strategies.get(category, {})
            
            # Find optimal strategy using enhanced scoring
            best_strategy = self._find_optimal_strategy(
                category, available_strategies, remaining_budget, timeline_days, threat_score
            )
            
            if best_strategy:
                selected_strategies.append(best_strategy)
                remaining_budget -= best_strategy['cost']
        
        # Calculate combined impact
        total_impact = self._calculate_combined_impact(selected_strategies)
        
        return {
            'strategies': selected_strategies,
            'total_cost': budget - remaining_budget,
            'remaining_budget': remaining_budget,
            'expected_impact': total_impact,
            'roi': total_impact / ((budget - remaining_budget) / 1000000) if remaining_budget < budget else 0,
            'implementation_timeline': self._create_timeline(selected_strategies)
        }
    
    def _find_optimal_strategy(self, category, strategies, budget, timeline, threat_score):
        """Find optimal strategy using advanced scoring"""
        best_strategy = None
        best_score = 0
        
        for strategy_name, strategy_data in strategies.items():
            if strategy_data['cost'] > budget or strategy_data['time'] > timeline:
                continue
            
            # Enhanced scoring algorithm
            effectiveness = self._get_learned_effectiveness(category, strategy_name)
            cost_efficiency = effectiveness / (strategy_data['cost'] / 1000000)  # Per million
            time_efficiency = effectiveness / (strategy_data['time'] / 30)  # Per month
            threat_relevance = min(1.0, threat_score / 1000)  # Normalize threat
            
            # Weighted scoring
            strategy_score = (
                effectiveness * 0.4 +
                cost_efficiency * 0.25 +
                time_efficiency * 0.2 +
                threat_relevance * 0.15
            )
            
            if strategy_score > best_score:
                best_score = strategy_score
                best_strategy = {
                    'category': category,
                    'strategy': strategy_name,
                    'effectiveness': effectiveness,
                    'cost': strategy_data['cost'],
                    'timeline': strategy_data['time'],
                    'score': strategy_score,
                    'confidence': self._calculate_strategy_confidence(category, strategy_name)
                }
        
        return best_strategy
    
    def adaptive_monitoring(self, area, strategies):
        """Enhanced adaptive monitoring system"""
        monitoring_results = []
        
        for strategy in strategies:
            # Simulate monitoring data
            current_effectiveness = np.random.uniform(0.3, 0.9)
            expected_effectiveness = strategy.get('effectiveness', 0.5)
            
            # Calculate performance ratio
            performance_ratio = current_effectiveness / expected_effectiveness
            
            # Determine adaptation needs
            if performance_ratio < 0.6:
                adaptation = 'CRITICAL'
                recommendations = [
                    'Increase resource allocation',
                    'Review implementation approach',
                    'Consider alternative strategies'
                ]
            elif performance_ratio < 0.8:
                adaptation = 'MODERATE'
                recommendations = [
                    'Fine-tune current approach',
                    'Monitor more closely',
                    'Minor adjustments needed'
                ]
            else:
                adaptation = 'MINIMAL'
                recommendations = [
                    'Continue current strategy',
                    'Document best practices',
                    'Consider scaling up'
                ]
            
            monitoring_results.append({
                'strategy': strategy['strategy'],
                'category': strategy['category'],
                'current_effectiveness': current_effectiveness,
                'expected_effectiveness': expected_effectiveness,
                'performance_ratio': performance_ratio,
                'adaptation_level': adaptation,
                'recommendations': recommendations,
                'confidence': min(1.0, performance_ratio + 0.1)
            })
            
            # Update learning memory
            self._update_strategy_performance(strategy, current_effectiveness)
        
        return {
            'area': area,
            'monitoring_timestamp': datetime.now().isoformat(),
            'overall_performance': np.mean([r['performance_ratio'] for r in monitoring_results]),
            'strategies': monitoring_results,
            'system_health': 'OPTIMAL' if all(r['performance_ratio'] > 0.7 for r in monitoring_results) else 'NEEDS_ATTENTION'
        }
    
    def generate_autonomous_alerts(self, area):
        """Generate intelligent autonomous alerts"""
        assessment = self.autonomous_threat_assessment(area)
        
        alerts = []
        
        # Threat level alerts
        if assessment['threat_level'] == 'CRITICAL':
            alerts.append({
                'type': 'IMMEDIATE_ACTION',
                'priority': 'CRITICAL',
                'message': f"CRITICAL THREAT: {area} requires immediate intervention",
                'actions': ['Deploy emergency response', 'Activate crisis protocols'],
                'timeline': 'Within 6 hours',
                'auto_escalate': True
            })
        
        elif assessment['threat_level'] == 'HIGH':
            alerts.append({
                'type': 'URGENT_PLANNING',
                'priority': 'HIGH',
                'message': f"HIGH RISK: {area} needs strategic intervention planning",
                'actions': ['Develop intervention plan', 'Allocate resources'],
                'timeline': 'Within 24 hours',
                'auto_escalate': False
            })
        
        # Category-specific alerts
        for category, score in assessment['threat_scores'].items():
            if score > 1500:  # High threshold
                alerts.append({
                    'type': 'CATEGORY_ALERT',
                    'priority': 'MEDIUM',
                    'message': f"Elevated {category.replace('_', ' ')} activity in {area}",
                    'actions': [f'Review {category} strategies', 'Increase monitoring'],
                    'timeline': 'Within 48 hours',
                    'category': category
                })
        
        return {
            'area': area,
            'alert_timestamp': datetime.now().isoformat(),
            'total_alerts': len(alerts),
            'alerts': alerts,
            'system_status': 'ACTIVE'
        }
    
    def learn_from_outcomes(self, strategy_id, actual_outcome):
        """Enhanced learning from outcomes"""
        if strategy_id not in self.memory:
            self.memory[strategy_id] = {
                'outcomes': [],
                'adjustments': [],
                'performance_history': []
            }
        
        # Store outcome
        self.memory[strategy_id]['outcomes'].append({
            'outcome': actual_outcome,
            'timestamp': datetime.now().isoformat()
        })
        
        # Calculate learning adjustment
        recent_outcomes = self.memory[strategy_id]['outcomes'][-5:]  # Last 5 outcomes
        avg_outcome = np.mean([o['outcome'] for o in recent_outcomes])
        
        # Update strategy effectiveness
        adjustment = (avg_outcome - 0.5) * self.learning_rate
        self.memory[strategy_id]['adjustments'].append(adjustment)
        
        return {
            'strategy_id': strategy_id,
            'learning_adjustment': adjustment,
            'average_performance': avg_outcome,
            'confidence_improvement': min(0.1, abs(adjustment))
        }
    
    def _get_learned_effectiveness(self, category, strategy):
        """Get effectiveness with learning adjustments"""
        base_effectiveness = self.strategies[category][strategy]['effectiveness']
        
        # Apply learning from similar strategies
        strategy_key = f"{category}_{strategy}"
        if strategy_key in self.strategy_performance:
            performance_history = self.strategy_performance[strategy_key]
            if performance_history:
                avg_performance = np.mean(performance_history[-10:])  # Last 10 performances
                adjustment = (avg_performance - base_effectiveness) * 0.3
                return max(0.1, min(1.0, base_effectiveness + adjustment))
        
        return base_effectiveness
    
    def _calculate_threat_level(self, max_threat, predicted_threat):
        """Calculate threat level using AI prediction"""
        combined_threat = (max_threat + predicted_threat) / 2
        
        if combined_threat > 2500:
            return 'CRITICAL'
        elif combined_threat > 1500:
            return 'HIGH'
        elif combined_threat > 800:
            return 'MEDIUM'
        else:
            return 'LOW'
    
    def _calculate_confidence(self, threat_scores):
        """Calculate assessment confidence"""
        if not threat_scores:
            return 0.1

        # Confidence based on data completeness and consistency
        non_zero_scores = sum(1 for score in threat_scores.values() if score > 0)
        completeness = non_zero_scores / len(threat_scores)

        # Consistency check - handle edge cases
        scores = list(threat_scores.values())
        if len(scores) > 1:
            mean_score = np.mean(scores)
            if mean_score > 0:
                consistency = 1 - (np.std(scores) / mean_score)
                consistency = max(0, min(1, consistency))  # Clamp to [0,1]
            else:
                consistency = 0.5
        else:
            consistency = 0.5

        confidence = completeness * 0.7 + consistency * 0.3
        return max(0.1, min(1.0, confidence))  # Ensure positive confidence
    
    def _determine_urgency(self, max_threat):
        """Determine intervention urgency"""
        if max_threat > 2000:
            return 'IMMEDIATE'
        elif max_threat > 1200:
            return 'URGENT'
        elif max_threat > 600:
            return 'PLANNED'
        else:
            return 'ROUTINE'
    
    def _rank_categories(self, threat_scores):
        """Rank categories by threat score"""
        return sorted(threat_scores.items(), key=lambda x: x[1], reverse=True)
    
    def _calculate_combined_impact(self, strategies):
        """Calculate combined impact of strategies"""
        if not strategies:
            return 0
        
        # Use multiplicative model for combined effectiveness
        combined_effectiveness = 1.0
        for strategy in strategies:
            effectiveness = strategy.get('effectiveness', 0.5)
            combined_effectiveness *= (1 - effectiveness)
        
        return 1 - combined_effectiveness
    
    def _create_timeline(self, strategies):
        """Create implementation timeline"""
        timeline = []
        current_date = datetime.now()
        
        # Sort strategies by timeline
        sorted_strategies = sorted(strategies, key=lambda x: x.get('timeline', 30))
        
        for i, strategy in enumerate(sorted_strategies):
            start_date = current_date + timedelta(days=i*7)
            end_date = start_date + timedelta(days=strategy.get('timeline', 30))
            
            timeline.append({
                'phase': i + 1,
                'strategy': strategy['strategy'],
                'category': strategy['category'],
                'start_date': start_date.strftime('%Y-%m-%d'),
                'end_date': end_date.strftime('%Y-%m-%d'),
                'duration_days': strategy.get('timeline', 30),
                'cost': strategy['cost']
            })
        
        return timeline
    
    def _calculate_strategy_confidence(self, category, strategy):
        """Calculate confidence in strategy selection"""
        base_confidence = 0.75
        
        # Adjust based on historical performance
        strategy_key = f"{category}_{strategy}"
        if strategy_key in self.strategy_performance:
            performance_history = self.strategy_performance[strategy_key]
            if len(performance_history) >= 3:
                avg_performance = np.mean(performance_history)
                confidence_adjustment = (avg_performance - 0.5) * 0.4
                return max(0.1, min(1.0, base_confidence + confidence_adjustment))
        
        return base_confidence
    
    def _update_strategy_performance(self, strategy, effectiveness):
        """Update strategy performance history"""
        strategy_key = f"{strategy['category']}_{strategy['strategy']}"
        
        if strategy_key not in self.strategy_performance:
            self.strategy_performance[strategy_key] = []
        
        self.strategy_performance[strategy_key].append(effectiveness)
        
        # Keep only last 20 performances
        if len(self.strategy_performance[strategy_key]) > 20:
            self.strategy_performance[strategy_key] = self.strategy_performance[strategy_key][-20:]
    
    def _create_default_assessment(self, area):
        """Create default assessment when no data available"""
        return {
            'area': area,
            'year': 2021,
            'timestamp': datetime.now().isoformat(),
            'threat_level': 'UNKNOWN',
            'threat_scores': {},
            'predicted_threat': 0,
            'confidence': 0.1,
            'urgency': 'ROUTINE',
            'priority_categories': []
        }
    
    def get_system_status(self):
        """Get overall system status"""
        return {
            'status': 'OPERATIONAL',
            'ai_models_trained': hasattr(self.threat_model, 'feature_importances_'),
            'data_loaded': not self.data.empty,
            'memory_entries': len(self.memory),
            'strategy_performance_tracked': len(self.strategy_performance),
            'last_update': datetime.now().isoformat(),
            'system_health': 'OPTIMAL'
        }

if __name__ == "__main__":
    # Demo enhanced agentic AI
    ai = EnhancedAgenticAI()
    
    print("=== ENHANCED AGENTIC AI SYSTEM ===")
    print(f"System Status: {ai.get_system_status()}")
    
    # Test threat assessment
    assessment = ai.autonomous_threat_assessment("Delhi", 2021)
    print(f"\nThreat Assessment for Delhi:")
    print(f"- Threat Level: {assessment['threat_level']}")
    print(f"- Confidence: {assessment['confidence']:.2%}")
    print(f"- Urgency: {assessment['urgency']}")
    
    # Test strategy selection
    strategies = ai.intelligent_strategy_selection(assessment, budget=10000000)
    print(f"\nStrategy Selection:")
    print(f"- Strategies: {len(strategies['strategies'])}")
    print(f"- Total Cost: Rs.{strategies['total_cost']:,}")
    print(f"- Expected Impact: {strategies['expected_impact']:.2%}")
    print(f"- ROI: {strategies['roi']:.2f}")