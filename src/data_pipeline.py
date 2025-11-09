import pandas as pd
import os

class CrimeDataPipeline:
    def __init__(self, data_dir=None):
        if data_dir is None:
            self.data_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")
        else:
            self.data_dir = data_dir
        self.datasets = {}
    
    def load_datasets(self):
        csv_files = [f for f in os.listdir(self.data_dir) if f.endswith('.csv')]
        for file in csv_files:
            name = file.replace('.csv', '')
            try:
                self.datasets[name] = pd.read_csv(os.path.join(self.data_dir, file), on_bad_lines='skip')
                print(f"Loaded: {name}")
            except Exception as e:
                print(f"Error loading {file}: {e}")
        return self.datasets
    
    def get_dataset(self, name):
        return self.datasets.get(name)
    
    def list_datasets(self):
        return list(self.datasets.keys())
    
    def view_dataset(self, name, rows=5):
        if name in self.datasets:
            df = self.datasets[name]
            print(f"\nDataset: {name}")
            print(f"Shape: {df.shape}")
            print(f"Columns: {list(df.columns)}")
            print(f"\nFirst {rows} rows:")
            print(df.head(rows))
        else:
            print(f"Dataset '{name}' not found")
    
    def normalize_schema(self, df, dataset_name):
        # Find common columns
        area_col = next((col for col in df.columns if 'Area' in col or 'State' in col), None)
        year_col = next((col for col in df.columns if 'Year' in col), None)
        
        if not area_col or not year_col:
            return None
            
        # Get numeric columns (crime counts)
        numeric_cols = df.select_dtypes(include=['number']).columns.tolist()
        if year_col in numeric_cols:
            numeric_cols.remove(year_col)
            
        # Create normalized dataframe
        normalized = df[[area_col, year_col] + numeric_cols].copy()
        normalized.columns = ['area', 'year'] + [f"{dataset_name}_{col}" for col in numeric_cols]
        
        # Sum numeric columns to get total crime count for this category
        crime_cols = [col for col in normalized.columns if col not in ['area', 'year']]
        normalized[f'{dataset_name}_total'] = normalized[crime_cols].sum(axis=1, skipna=True)
        
        return normalized[['area', 'year', f'{dataset_name}_total']]
    
    def create_merged_dataset(self):
        all_normalized = []
        
        for name, df in self.datasets.items():
            if name == 'unified_crime_dataset':
                continue
                
            normalized = self.normalize_schema(df, name)
            if normalized is not None:
                all_normalized.append(normalized)
        
        if not all_normalized:
            return None
            
        # Concatenate all normalized data
        combined = pd.concat(all_normalized, ignore_index=True)
        
        # Group by area and year, sum crime totals
        merged_data = combined.groupby(['area', 'year']).sum().reset_index()
        
        # Save merged dataset
        merged_data.to_csv(os.path.join(self.data_dir, 'merged_crime_features.csv'), index=False)
        print(f"Merged dataset created with {len(merged_data)} rows")
        return merged_data

if __name__ == "__main__":
    pipeline = CrimeDataPipeline()
    datasets = pipeline.load_datasets()
    print(f"Loaded {len(datasets)} datasets")
    
    # Create merged dataset with normalized schema
    merged = pipeline.create_merged_dataset()
    print(f"\nMerged dataset shape: {merged.shape}")
    print(f"Crime categories: {[col for col in merged.columns if col.endswith('_total')]}")
    print(f"\nSample data:")
    print(merged.head())