import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import mean_squared_error, r2_score
import xgboost as xgb
import joblib
from data_pipeline import CrimeDataPipeline

class AdvancedCrimePredictor:
    def __init__(self):
        self.pipeline = CrimeDataPipeline()
        self.model = xgb.XGBRegressor(n_estimators=200, max_depth=6, learning_rate=0.1, random_state=42)
        self.label_encoder = LabelEncoder()
        
    def prepare_features(self, data):
        # Calculate total crimes
        crime_cols = [col for col in data.columns if col.endswith('_total')]
        data['total_crimes'] = data[crime_cols].sum(axis=1)
        
        # Sort by area and year
        data = data.sort_values(['area', 'year'])
        
        # Create lag features (previous year's crimes)
        data['prev_year_crimes'] = data.groupby('area')['total_crimes'].shift(1)
        data['prev_2year_crimes'] = data.groupby('area')['total_crimes'].shift(2)
        
        # Create trend features
        data['crime_trend'] = data.groupby('area')['total_crimes'].pct_change()
        
        # Create target (next year's crimes)
        data['target'] = data.groupby('area')['total_crimes'].shift(-1)
        
        # Remove rows without sufficient data
        data = data.dropna(subset=['target', 'prev_year_crimes'])
        
        # Encode area
        data['area_encoded'] = self.label_encoder.fit_transform(data['area'])
        
        # Cyclical year features
        data['year_sin'] = np.sin(2 * np.pi * (data['year'] - data['year'].min()) / (data['year'].max() - data['year'].min()))
        data['year_cos'] = np.cos(2 * np.pi * (data['year'] - data['year'].min()) / (data['year'].max() - data['year'].min()))
        
        return data, crime_cols
    
    def get_risk_level(self, predicted_crimes):
        if predicted_crimes < 500:
            return "🟢 Low Risk", "green"
        elif predicted_crimes < 1500:
            return "🟡 Medium Risk", "yellow"
        else:
            return "🔴 High Risk", "red"
    
    def train_model(self):
        # Load data
        data = pd.read_csv(self.pipeline.data_dir + '/merged_crime_features.csv')
        data, crime_cols = self.prepare_features(data)
        
        # Select features
        features = ['area_encoded', 'year', 'year_sin', 'year_cos', 'prev_year_crimes', 
                   'prev_2year_crimes', 'crime_trend'] + crime_cols
        
        X = data[features]
        y = data['target']
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
        
        # Train XGBoost model
        self.model.fit(X_train, y_train)
        
        # Predictions
        y_pred = self.model.predict(X_test)
        
        # Evaluate
        rmse = np.sqrt(mean_squared_error(y_test, y_pred))
        r2 = r2_score(y_test, y_pred)
        
        # Baseline comparison
        baseline_pred = np.full_like(y_test, y_train.mean())
        baseline_rmse = np.sqrt(mean_squared_error(y_test, baseline_pred))
        
        print(f"Advanced Model Performance:")
        print(f"RMSE: {rmse:.2f}")
        print(f"R² Score: {r2:.3f}")
        print(f"Baseline RMSE: {baseline_rmse:.2f}")
        print(f"Improvement: {((baseline_rmse - rmse) / baseline_rmse * 100):.1f}%")
        
        # Feature importance
        feature_importance = pd.DataFrame({
            'feature': X.columns,
            'importance': self.model.feature_importances_
        }).sort_values('importance', ascending=False)
        
        print("\nTop 10 Most Important Features:")
        print(feature_importance.head(10))
        
        # Risk level analysis
        print("\nRisk Level Distribution in Test Set:")
        risk_counts = {"Low": 0, "Medium": 0, "High": 0}
        for pred in y_pred:
            risk, _ = self.get_risk_level(pred)
            if "Low" in risk:
                risk_counts["Low"] += 1
            elif "Medium" in risk:
                risk_counts["Medium"] += 1
            else:
                risk_counts["High"] += 1
        
        for level, count in risk_counts.items():
            print(f"{level} Risk: {count} areas ({count/len(y_pred)*100:.1f}%)")
        
        # Save model
        joblib.dump(self.model, self.pipeline.data_dir + '/advanced_crime_model.pkl')
        joblib.dump(self.label_encoder, self.pipeline.data_dir + '/advanced_label_encoder.pkl')
        
        return rmse, r2, feature_importance
    
    def predict_with_risk(self, area, year, historical_data=None):
        # Load model if needed
        try:
            self.model = joblib.load(self.pipeline.data_dir + '/advanced_crime_model.pkl')
            self.label_encoder = joblib.load(self.pipeline.data_dir + '/advanced_label_encoder.pkl')
        except:
            print("Model not found. Training first...")
            self.train_model()
        
        # For demo, use sample features (in real use, pass actual historical data)
        if historical_data is None:
            # Sample prediction with dummy data
            area_encoded = 0  # Would encode actual area
            features = [area_encoded, year, 0.5, 0.5, 1000, 950, 0.05] + [100] * 19
        else:
            features = historical_data
        
        # Make prediction
        prediction = self.model.predict([features])[0]
        risk_level, color = self.get_risk_level(prediction)
        
        return {
            'predicted_crimes': round(prediction),
            'risk_level': risk_level,
            'risk_color': color,
            'area': area,
            'year': year
        }
    
    def generate_risk_report(self, areas, year):
        results = []
        for area in areas:
            result = self.predict_with_risk(area, year)
            results.append(result)
        
        # Sort by predicted crimes (highest risk first)
        results.sort(key=lambda x: x['predicted_crimes'], reverse=True)
        
        print(f"\nCrime Risk Report for {year}:")
        print("=" * 50)
        for result in results:
            print(f"{result['area']}: {result['predicted_crimes']} crimes - {result['risk_level']}")
        
        return results

if __name__ == "__main__":
    predictor = AdvancedCrimePredictor()
    
    print("Training Advanced Crime Prediction Model with XGBoost...")
    rmse, r2, importance = predictor.train_model()
    
    print(f"\nAdvanced model trained successfully!")
    
    # Demo prediction
    sample_areas = ["Delhi", "Mumbai", "Kolkata"]
    predictor.generate_risk_report(sample_areas, 2024)