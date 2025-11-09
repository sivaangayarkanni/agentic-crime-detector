import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from data_pipeline import CrimeDataPipeline

class CrimeEDA:
    def __init__(self):
        self.pipeline = CrimeDataPipeline()
        self.pipeline.load_datasets()
        self.merged_data = pd.read_csv(self.pipeline.data_dir + '/merged_crime_features.csv')
        
    def top_states_by_crime(self):
        # Calculate total crimes by state
        crime_cols = [col for col in self.merged_data.columns if col.endswith('_total')]
        self.merged_data['total_crimes'] = self.merged_data[crime_cols].sum(axis=1)
        
        top_states = self.merged_data.groupby('area')['total_crimes'].sum().sort_values(ascending=False).head(10)
        
        plt.figure(figsize=(12, 6))
        top_states.plot(kind='bar')
        plt.title('Top 10 States by Total Crime Count')
        plt.xlabel('State/UT')
        plt.ylabel('Total Crimes')
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.savefig(self.pipeline.data_dir + '/top_states_crime.png')
        plt.show()
        
        return top_states
    
    def crime_trends_over_years(self):
        yearly_crimes = self.merged_data.groupby('year')['total_crimes'].sum()
        
        plt.figure(figsize=(10, 6))
        yearly_crimes.plot(kind='line', marker='o')
        plt.title('Crime Trends Over Years')
        plt.xlabel('Year')
        plt.ylabel('Total Crimes')
        plt.grid(True)
        plt.tight_layout()
        plt.savefig(self.pipeline.data_dir + '/crime_trends.png')
        plt.show()
        
        return yearly_crimes
    
    def correlation_heatmap(self):
        crime_cols = [col for col in self.merged_data.columns if col.endswith('_total')]
        correlation_matrix = self.merged_data[crime_cols].corr()
        
        plt.figure(figsize=(15, 12))
        sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', center=0, fmt='.2f')
        plt.title('Correlation Heatmap Between Crime Types')
        plt.tight_layout()
        plt.savefig(self.pipeline.data_dir + '/correlation_heatmap.png')
        plt.show()
        
        return correlation_matrix
    
    def generate_summary_stats(self):
        crime_cols = [col for col in self.merged_data.columns if col.endswith('_total')]
        summary = self.merged_data[crime_cols].describe()
        
        print("Crime Statistics Summary:")
        print(summary)
        
        return summary

if __name__ == "__main__":
    eda = CrimeEDA()
    
    print("1. Top 10 States by Crime:")
    top_states = eda.top_states_by_crime()
    print(top_states)
    
    print("\n2. Crime Trends Over Years:")
    trends = eda.crime_trends_over_years()
    print(trends)
    
    print("\n3. Generating Correlation Heatmap...")
    corr = eda.correlation_heatmap()
    
    print("\n4. Summary Statistics:")
    stats = eda.generate_summary_stats()