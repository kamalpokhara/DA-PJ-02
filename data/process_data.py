import pandas as pd
import os

def process_data(input_file, output_file):
    data = pd.read_csv(input_file)

    data.columns = data.columns.str.lower()
    data['timestamp'] = pd.to_datetime(data['timestamp'], unit = 's')

    # rename Timestamp to datetime
    data = data.rename(columns={'timestamp':'datetime'})
    print(data.columns)
    print(f"Random 4 sample data \n {data.sample(4)}")

    print("Saving Data ...")

    data.to_csv(output_file, index=False)

    print(f"... data saved to {output_file}")


if __name__ == "__main__":
    INPUT_FILE = 'btcusd_1-min_data.csv'
    OUTPUT_FILE = 'processed_btv_data.csv'

    process_data(INPUT_FILE, OUTPUT_FILE)    

