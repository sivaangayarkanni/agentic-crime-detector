import pandas as pd
import numpy as np
from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import StandardScaler
from data_pipeline import CrimeDataPipeline

class CrimeAnomalyDetector:
    def __init__(self):
        self.pipeline = CrimeDataPipeline()
        self.model = IsolationForest(contamination=0.1, random_state=42)
        self.scaler = StandardScaler()
        
    def detect_anomalies(self):
        data = pd.read_csv(self.pipeline.data_dir + '/merged_crime_features.csv')
        
        # Prepare features
        crime_cols = [col for col in data.columns if col.endswith('_total')]
        X = data[crime_cols].fillna(0)
        
        # Scale and detect
        X_scaled = self.scaler.fit_transform(X)
        anomalies = self.model.fit_predict(X_scaled)
        
        # Add anomaly flag
        data['is_anomaly'] = anomalies == -1
        anomaly_areas = data[data['is_anomaly']][['area', 'year'] + crime_cols]
        
        return anomaly_areas
    
    def get_anomaly_insights(self):
        anomalies = self.detect_anomalies()
        insights = []
        
        for _, row in anomalies.iterrows():
            crime_cols = [col for col in row.index if col.endswith('_total')]
            max_crime = row[crime_cols].idxmax()
            insights.append({
                'area': row['area'],
                'year': row['year'],
                'anomaly_type': max_crime.replace('_total', ''),
                'severity': 'HIGH' if row[crime_cols].max() > 1000 else 'MEDIUM'
            })
        
        return insights

if __name__ == "__main__":
    detector = CrimeAnomalyDetector()
    anomalies = detector.get_anomaly_insights()
    print(f"Detected {len(anomalies)} anomalies")
    for anomaly in anomalies:
        print(f"{anomaly['area']}: {anomaly['anomaly_type']} - {anomaly['severity']}")