#from pathlib import Path

# This script is located in a subfolder so you need to navigate up to the parent (src) and then its parent (project root), then down to the 'data' directory and finally the .csv file
#csv_file = Path(__file__).parent.parent.joinpath('data', 'example.csv')
#csv_file_v2 = Path(__file__).parent.parent / 'data' / 'example.csv'  # also works

# Check if the file exists
#if csv_file.exists():
    #print(f"CSV file found: {csv_file}")
#else:
    #print("CSV file not found.")

from importlib.resources import files
import csv

paralympics_datafile_csv = files("activities.data").joinpath("paralympics_raw.csv")

if __name__ == '__main__':
    data_file =  paralympics_datafile_csv 

    with data_file.open('rb') as csv_file:  # open via resource handle
        text_iter = (line.decode('utf-8') for line in csv_file)  # decode bytes to text
        csv_reader = csv.reader(text_iter, delimiter=',')
        first_row = next(csv_reader)
        print(first_row)
        