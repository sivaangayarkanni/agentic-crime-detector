import pandas as pd
import numpy as np
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
import matplotlib.pyplot as plt
from data_pipeline import CrimeDataPipeline

class CrimePatternRecognizer:
    def __init__(self):
        self.pipeline = CrimeDataPipeline()
        self.kmeans = KMeans(n_clusters=5, random_state=42)
        self.pca = PCA(n_components=2)
        
    def identify_crime_patterns(self):
        data = pd.read_csv(self.pipeline.data_dir + '/merged_crime_features.csv')
        
        # Prepare features
        crime_cols = [col for col in data.columns if col.endswith('_total')]
        X = data[crime_cols].fillna(0)
        
        # Cluster analysis
        clusters = self.kmeans.fit_predict(X)
        data['crime_pattern'] = clusters
        
        # Pattern analysis
        patterns = {}
        for cluster in range(5):
            cluster_data = data[data['crime_pattern'] == cluster]
            dominant_crime = cluster_data[crime_cols].mean().idxmax()
            patterns[cluster] = {
                'name': f"Pattern_{cluster}",
                'dominant_crime': dominant_crime.replace('_total', ''),
                'areas': cluster_data['area'].tolist(),
                'risk_level': 'HIGH' if cluster_data[crime_cols].mean().max() > 500 else 'MEDIUM'
            }
        
        return patterns
    
    def predict_crime_hotspots(self):
        data = pd.read_csv(self.pipeline.data_dir + '/merged_crime_features.csv')
        
        # Calculate crime density
        crime_cols = [col for col in data.columns if col.endswith('_total')]
        data['crime_density'] = data[crime_cols].sum(axis=1)
        
        # Identify hotspots (top 20%)
        threshold = data['crime_density'].quantile(0.8)
        hotspots = data[data['crime_density'] >= threshold]
        
        return hotspots[['area', 'year', 'crime_density']].sort_values('crime_density', ascending=False)

if __name__ == "__main__":
    recognizer = CrimePatternRecognizer()
    patterns = recognizer.identify_crime_patterns()
    hotspots = recognizer.predict_crime_hotspots()
    
    print("Crime Patterns Identified:")
    for pattern_id, pattern in patterns.items():
        print(f"{pattern['name']}: {pattern['dominant_crime']} - {pattern['risk_level']}")
    
    print(f"\nTop Crime Hotspots:")
    print(hotspots.head())