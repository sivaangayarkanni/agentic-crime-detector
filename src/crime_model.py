import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import mean_squared_error, r2_score
import joblib
from data_pipeline import CrimeDataPipeline

class CrimePredictor:
    def __init__(self):
        self.pipeline = CrimeDataPipeline()
        self.model = RandomForestRegressor(n_estimators=100, random_state=42)
        self.label_encoder = LabelEncoder()
        
    def prepare_data(self):
        # Load merged dataset
        data = pd.read_csv(self.pipeline.data_dir + '/merged_crime_features.csv')
        
        # Calculate total crimes
        crime_cols = [col for col in data.columns if col.endswith('_total')]
        data['total_crimes'] = data[crime_cols].sum(axis=1)
        
        # Sort by area and year
        data = data.sort_values(['area', 'year'])
        
        # Create target (next year's crimes)
        data['target'] = data.groupby('area')['total_crimes'].shift(-1)
        
        # Remove rows without target
        data = data.dropna(subset=['target'])
        
        # Encode area
        data['area_encoded'] = self.label_encoder.fit_transform(data['area'])
        
        # Select features
        features = ['area_encoded', 'year'] + crime_cols
        X = data[features]
        y = data['target']
        
        return X, y, data
    
    def train_model(self):
        X, y, data = self.prepare_data()
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
        
        # Train model
        self.model.fit(X_train, y_train)
        
        # Predictions
        y_pred = self.model.predict(X_test)
        
        # Evaluate
        rmse = np.sqrt(mean_squared_error(y_test, y_pred))
        r2 = r2_score(y_test, y_pred)
        
        # Baseline (mean prediction)
        baseline_pred = np.full_like(y_test, y_train.mean())
        baseline_rmse = np.sqrt(mean_squared_error(y_test, baseline_pred))
        
        print(f"Model RMSE: {rmse:.2f}")
        print(f"Model R² Score: {r2:.3f}")
        print(f"Baseline RMSE: {baseline_rmse:.2f}")
        print(f"Improvement over baseline: {((baseline_rmse - rmse) / baseline_rmse * 100):.1f}%")
        
        # Feature importance
        feature_importance = pd.DataFrame({
            'feature': X.columns,
            'importance': self.model.feature_importances_
        }).sort_values('importance', ascending=False)
        
        print("\nTop 10 Most Important Features:")
        print(feature_importance.head(10))
        
        # Save model
        joblib.dump(self.model, self.pipeline.data_dir + '/crime_model.pkl')
        joblib.dump(self.label_encoder, self.pipeline.data_dir + '/label_encoder.pkl')
        
        return rmse, r2, feature_importance
    
    def predict_crime(self, area, year, crime_features):
        # Load model if not trained
        try:
            self.model = joblib.load(self.pipeline.data_dir + '/crime_model.pkl')
            self.label_encoder = joblib.load(self.pipeline.data_dir + '/label_encoder.pkl')
        except:
            print("Model not found. Training first...")
            self.train_model()
        
        # Encode area
        area_encoded = self.label_encoder.transform([area])[0]
        
        # Create feature vector
        features = [area_encoded, year] + crime_features
        prediction = self.model.predict([features])[0]
        
        return prediction

if __name__ == "__main__":
    predictor = CrimePredictor()
    
    print("Training Crime Prediction Model...")
    rmse, r2, importance = predictor.train_model()
    
    print(f"\nModel trained successfully!")
    print(f"Model saved to: {predictor.pipeline.data_dir}/crime_model.pkl")