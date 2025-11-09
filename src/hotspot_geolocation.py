import pandas as pd
import numpy as np
from sklearn.cluster import DBSCAN
from sklearn.preprocessing import StandardScaler
import folium
from folium.plugins import HeatMap
from data_pipeline import CrimeDataPipeline

class CrimeHotspotGeolocator:
    def __init__(self):
        self.pipeline = CrimeDataPipeline()
        
        # Indian state coordinates (approximate centers)
        self.state_coordinates = {
            'Andhra Pradesh': [15.9129, 79.7400],
            'Arunachal Pradesh': [28.2180, 94.7278],
            'Assam': [26.2006, 92.9376],
            'Bihar': [25.0961, 85.3131],
            'Chhattisgarh': [21.2787, 81.8661],
            'Delhi': [28.7041, 77.1025],
            'Goa': [15.2993, 74.1240],
            'Gujarat': [23.0225, 72.5714],
            'Haryana': [29.0588, 76.0856],
            'Himachal Pradesh': [31.1048, 77.1734],
            'Jharkhand': [23.6102, 85.2799],
            'Karnataka': [15.3173, 75.7139],
            'Kerala': [10.8505, 76.2711],
            'Madhya Pradesh': [22.9734, 78.6569],
            'Maharashtra': [19.7515, 75.7139],
            'Manipur': [24.6637, 93.9063],
            'Meghalaya': [25.4670, 91.3662],
            'Mizoram': [23.1645, 92.9376],
            'Nagaland': [26.1584, 94.5624],
            'Odisha': [20.9517, 85.0985],
            'Punjab': [31.1471, 75.3412],
            'Rajasthan': [27.0238, 74.2179],
            'Sikkim': [27.5330, 88.5122],
            'Tamil Nadu': [11.1271, 78.6569],
            'Telangana': [18.1124, 79.0193],
            'Tripura': [23.9408, 91.9882],
            'Uttar Pradesh': [26.8467, 80.9462],
            'Uttarakhand': [30.0668, 79.0193],
            'West Bengal': [22.9868, 87.8550],
            'Jammu and Kashmir': [34.0837, 74.7973],
            'Ladakh': [34.1526, 77.5771]
        }
    
    def detect_crime_hotspots(self, year=None, crime_threshold=1000):
        """Detect crime hotspots using clustering and thresholds"""
        try:
            data = pd.read_csv(self.pipeline.data_dir + '/merged_crime_features.csv')
            
            if year:
                data = data[data['year'] == year]
            
            # Calculate total crimes per area
            crime_cols = [col for col in data.columns if col.endswith('_total')]
            data['total_crimes'] = data[crime_cols].sum(axis=1)
            
            # Identify hotspots based on threshold
            hotspots = data[data['total_crimes'] >= crime_threshold].copy()
            
            # Add coordinates
            hotspots['latitude'] = hotspots['area'].map(lambda x: self.state_coordinates.get(x, [0, 0])[0])
            hotspots['longitude'] = hotspots['area'].map(lambda x: self.state_coordinates.get(x, [0, 0])[1])
            
            # Remove areas without coordinates
            hotspots = hotspots[(hotspots['latitude'] != 0) & (hotspots['longitude'] != 0)]
            
            # Classify hotspot intensity
            hotspots['intensity'] = pd.cut(
                hotspots['total_crimes'], 
                bins=[0, 1000, 2000, 5000, float('inf')],
                labels=['Low', 'Medium', 'High', 'Critical']
            )
            
            return hotspots[['area', 'year', 'total_crimes', 'latitude', 'longitude', 'intensity']]
            
        except Exception as e:
            print(f"Error detecting hotspots: {e}")
            return pd.DataFrame()
    
    def create_hotspot_map(self, year=None, save_path=None):
        """Create interactive hotspot map"""
        hotspots = self.detect_crime_hotspots(year)
        
        if hotspots.empty:
            return None
        
        # Create base map centered on India
        india_center = [20.5937, 78.9629]
        m = folium.Map(location=india_center, zoom_start=5, tiles='OpenStreetMap')
        
        # Color mapping for intensity
        color_map = {
            'Low': 'green',
            'Medium': 'orange', 
            'High': 'red',
            'Critical': 'darkred'
        }
        
        # Add hotspot markers
        for _, row in hotspots.iterrows():
            color = color_map.get(row['intensity'], 'blue')
            
            folium.CircleMarker(
                location=[row['latitude'], row['longitude']],
                radius=min(50, row['total_crimes'] / 100),  # Scale radius by crime count
                popup=f"""
                <b>{row['area']}</b><br>
                Year: {row['year']}<br>
                Total Crimes: {row['total_crimes']:,}<br>
                Intensity: {row['intensity']}
                """,
                color=color,
                fill=True,
                fillColor=color,
                fillOpacity=0.7
            ).add_to(m)
        
        # Add heatmap layer
        heat_data = [[row['latitude'], row['longitude'], row['total_crimes']] 
                    for _, row in hotspots.iterrows()]
        
        HeatMap(heat_data, radius=50, blur=25, gradient={
            0.2: 'blue', 0.4: 'lime', 0.6: 'orange', 1: 'red'
        }).add_to(m)
        
        # Add legend
        legend_html = '''
        <div style="position: fixed; 
                    bottom: 50px; left: 50px; width: 150px; height: 120px; 
                    background-color: white; border:2px solid grey; z-index:9999; 
                    font-size:14px; padding: 10px">
        <p><b>Crime Intensity</b></p>
        <p><i class="fa fa-circle" style="color:green"></i> Low (< 1K)</p>
        <p><i class="fa fa-circle" style="color:orange"></i> Medium (1K-2K)</p>
        <p><i class="fa fa-circle" style="color:red"></i> High (2K-5K)</p>
        <p><i class="fa fa-circle" style="color:darkred"></i> Critical (> 5K)</p>
        </div>
        '''
        m.get_root().html.add_child(folium.Element(legend_html))
        
        if save_path:
            m.save(save_path)
        
        return m
    
    def predict_future_hotspots(self, prediction_year=2025):
        """Predict future hotspots based on trends"""
        try:
            data = pd.read_csv(self.pipeline.data_dir + '/merged_crime_features.csv')
            
            # Calculate trends for each area
            predictions = []
            
            for area in data['area'].unique():
                area_data = data[data['area'] == area].sort_values('year')
                
                if len(area_data) >= 2:
                    # Calculate crime trend
                    crime_cols = [col for col in area_data.columns if col.endswith('_total')]
                    area_data['total_crimes'] = area_data[crime_cols].sum(axis=1)
                    
                    # Simple linear trend
                    years = area_data['year'].values
                    crimes = area_data['total_crimes'].values
                    
                    if len(years) >= 2:
                        trend = (crimes[-1] - crimes[0]) / (years[-1] - years[0])
                        last_year_crimes = crimes[-1]
                        years_ahead = prediction_year - years[-1]
                        
                        predicted_crimes = max(0, last_year_crimes + (trend * years_ahead))
                        
                        predictions.append({
                            'area': area,
                            'predicted_year': prediction_year,
                            'predicted_crimes': predicted_crimes,
                            'trend': 'Increasing' if trend > 0 else 'Decreasing',
                            'confidence': min(1.0, len(area_data) / 5)  # More data = higher confidence
                        })
            
            predictions_df = pd.DataFrame(predictions)
            
            # Add coordinates
            predictions_df['latitude'] = predictions_df['area'].map(lambda x: self.state_coordinates.get(x, [0, 0])[0])
            predictions_df['longitude'] = predictions_df['area'].map(lambda x: self.state_coordinates.get(x, [0, 0])[1])
            
            # Remove areas without coordinates
            predictions_df = predictions_df[(predictions_df['latitude'] != 0) & (predictions_df['longitude'] != 0)]
            
            return predictions_df.sort_values('predicted_crimes', ascending=False)
            
        except Exception as e:
            print(f"Error predicting hotspots: {e}")
            return pd.DataFrame()
    
    def analyze_hotspot_patterns(self, year=None):
        """Analyze patterns in crime hotspots"""
        hotspots = self.detect_crime_hotspots(year)
        
        if hotspots.empty:
            return {}
        
        analysis = {
            'total_hotspots': len(hotspots),
            'intensity_distribution': hotspots['intensity'].value_counts().to_dict(),
            'top_5_hotspots': hotspots.nlargest(5, 'total_crimes')[['area', 'total_crimes']].to_dict('records'),
            'geographic_clusters': self._identify_geographic_clusters(hotspots),
            'risk_assessment': self._assess_overall_risk(hotspots)
        }
        
        return analysis
    
    def _identify_geographic_clusters(self, hotspots):
        """Identify geographic clusters of hotspots"""
        if len(hotspots) < 2:
            return []
        
        # Use DBSCAN clustering on coordinates
        coords = hotspots[['latitude', 'longitude']].values
        scaler = StandardScaler()
        coords_scaled = scaler.fit_transform(coords)
        
        clustering = DBSCAN(eps=0.5, min_samples=2).fit(coords_scaled)
        hotspots['cluster'] = clustering.labels_
        
        clusters = []
        for cluster_id in set(clustering.labels_):
            if cluster_id != -1:  # -1 is noise
                cluster_points = hotspots[hotspots['cluster'] == cluster_id]
                clusters.append({
                    'cluster_id': cluster_id,
                    'areas': cluster_points['area'].tolist(),
                    'total_crimes': cluster_points['total_crimes'].sum(),
                    'center_lat': cluster_points['latitude'].mean(),
                    'center_lon': cluster_points['longitude'].mean()
                })
        
        return clusters
    
    def _assess_overall_risk(self, hotspots):
        """Assess overall risk level"""
        if hotspots.empty:
            return 'LOW'
        
        critical_count = len(hotspots[hotspots['intensity'] == 'Critical'])
        high_count = len(hotspots[hotspots['intensity'] == 'High'])
        
        if critical_count >= 3:
            return 'CRITICAL'
        elif critical_count >= 1 or high_count >= 5:
            return 'HIGH'
        elif high_count >= 2:
            return 'MEDIUM'
        else:
            return 'LOW'
    
    def generate_hotspot_report(self, year=None):
        """Generate comprehensive hotspot report"""
        hotspots = self.detect_crime_hotspots(year)
        analysis = self.analyze_hotspot_patterns(year)
        predictions = self.predict_future_hotspots()
        
        report = {
            'timestamp': pd.Timestamp.now(),
            'year_analyzed': year or 'All Years',
            'hotspots_detected': len(hotspots),
            'risk_level': analysis.get('risk_assessment', 'UNKNOWN'),
            'top_hotspots': analysis.get('top_5_hotspots', []),
            'geographic_clusters': len(analysis.get('geographic_clusters', [])),
            'future_predictions': len(predictions),
            'recommendations': self._generate_recommendations(analysis)
        }
        
        return report
    
    def _generate_recommendations(self, analysis):
        """Generate actionable recommendations"""
        recommendations = []
        
        risk_level = analysis.get('risk_assessment', 'LOW')
        
        if risk_level == 'CRITICAL':
            recommendations.extend([
                'Deploy emergency response teams to critical hotspots',
                'Implement immediate intervention measures',
                'Coordinate with central authorities for additional resources'
            ])
        elif risk_level == 'HIGH':
            recommendations.extend([
                'Increase police presence in high-risk areas',
                'Launch targeted crime prevention campaigns',
                'Enhance surveillance systems'
            ])
        else:
            recommendations.extend([
                'Continue routine monitoring',
                'Maintain current prevention strategies',
                'Focus on community engagement programs'
            ])
        
        return recommendations

if __name__ == "__main__":
    # Demo hotspot detection
    geolocator = CrimeHotspotGeolocator()
    
    print("=== CRIME HOTSPOT & GEOLOCATION ANALYSIS ===")
    
    # Detect hotspots
    hotspots = geolocator.detect_crime_hotspots(2021)
    print(f"Detected {len(hotspots)} crime hotspots for 2021")
    
    # Analyze patterns
    analysis = geolocator.analyze_hotspot_patterns(2021)
    print(f"Overall Risk Level: {analysis.get('risk_assessment', 'UNKNOWN')}")
    
    # Future predictions
    predictions = geolocator.predict_future_hotspots(2025)
    print(f"Predicted {len(predictions)} future hotspots for 2025")
    
    # Generate report
    report = geolocator.generate_hotspot_report(2021)
    print(f"Generated comprehensive report with {len(report['recommendations'])} recommendations")