import pandas as pd

def inspect_data(file_path):

    data = pd.read_csv(file_path)
   
    print(f"Rows, Columns: {data.shape}")
    print(f"Columns: {data.columns}")
    
    print("\n RANDOM DATA SAMPLE (7 Rows):")
    print(data.sample(7))
    
    print("\n DATA TYPES & MEMORY USAGE:")

    data.info(memory_usage='deep')

    print("\n MISSING VALUES PER COLUMN:")
    print(data.isnull().sum())

    print("\n STATISTICAL DESCRIPTION (Numeric):")
    print(data.describe())

if __name__ == "__main__":
    FILE_PATH = './btcusd_1-min_data.csv'
    inspect_data(FILE_PATH) 
  


  