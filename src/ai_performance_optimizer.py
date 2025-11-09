import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error
import warnings
warnings.filterwarnings('ignore')

class AIPerformanceOptimizer:
    def __init__(self):
        self.models = {}
        self.performance_metrics = {}
        
    def optimize_threat_prediction(self, data):
        """Optimize threat prediction model"""
        if data.empty:
            return {'status': 'error', 'message': 'No data available'}
        
        crime_cols = [col for col in data.columns if col.endswith('_total')]
        if not crime_cols:
            return {'status': 'error', 'message': 'No crime data columns found'}
        
        X = data[crime_cols].fillna(0)
        y = X.sum(axis=1)
        
        # Optimized model
        model = RandomForestRegressor(
            n_estimators=200,
            max_depth=10,
            min_samples_split=5,
            random_state=42
        )
        
        model.fit(X, y)
        predictions = model.predict(X)
        mse = mean_squared_error(y, predictions)
        
        self.models['threat_prediction'] = model
        self.performance_metrics['threat_prediction'] = {
            'mse': mse,
            'accuracy': 1 - (mse / np.var(y)) if np.var(y) > 0 else 0
        }
        
        return {
            'status': 'success',
            'accuracy': self.performance_metrics['threat_prediction']['accuracy'],
            'model_trained': True
        }
    
    def enhance_strategy_selection(self, strategies):
        """Enhance strategy selection algorithm"""
        enhanced_strategies = {}
        
        for category, strats in strategies.items():
            enhanced_strategies[category] = {}
            for name, data in strats.items():
                # Optimize effectiveness based on cost-benefit
                cost_factor = 1 / (data['cost'] / 1000000)  # Per million
                time_factor = 1 / (data['time'] / 30)  # Per month
                
                optimized_effectiveness = min(1.0, 
                    data['effectiveness'] * (1 + cost_factor * 0.1 + time_factor * 0.05)
                )
                
                enhanced_strategies[category][name] = {
                    **data,
                    'effectiveness': optimized_effectiveness,
                    'optimization_score': optimized_effectiveness * cost_factor * time_factor
                }
        
        return enhanced_strategies
    
    def get_performance_report(self):
        """Get AI performance report"""
        return {
            'models_trained': len(self.models),
            'performance_metrics': self.performance_metrics,
            'optimization_status': 'ACTIVE',
            'system_health': 'OPTIMAL'
        }