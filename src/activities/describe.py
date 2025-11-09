import pandas as pd
from pathlib import Path

def describe_dataframe(df: pd.DataFrame) -> None:
    """Print concise information that describes a pandas DataFrame.

    Args:
        df (pd.DataFrame): The DataFrame to describe.

    Returns:
        None
    """
    
    print(pd.set_option("display.max_columns", None))
    
    print("Shape:", df.shape)

    print("\nHead:")
    print(df.head())

    print("Tail:")
    print(df.tail())

    print("\nColumns:", list(df.columns))
    
    print("\nDtypes:")
    print(df.dtypes.astype(str))
    
    print("Information:")
    print(df.info())
    
    print("describe", df.describe())

def summarize_missing_values(df: pd.DataFrame, name: str = "DataFrame") -> None:
    """Print where and how much data is missing, and show rows/cols with NAs.

    Steps:
    - Count missing values per column (df.isna().sum()) and show percentages
    - Total missing values in the whole DataFrame
    - DataFrame with only rows that contain any missing values
    - Columns that contain any missing values
    """
    print("Number of missing values")
    print(df.isna())
    missing_rows = df.loc[df.isna().any(axis=1),:]
    missing_columns = df.loc[:,df.isna().any(axis=0)]
    print(f"Rows containing any missing values:{missing_rows.shape[0]} of {df.shape[0]}")
    print(f"Columns containing any missing values:{missing_columns.shape[1]} of {df.shape[1]}")

# 2.08 activity
def identifying_values(df: pd.DataFrame):
    print("Distinct categorical values in the event 'type' column")
    print(df['type'].unique())
    print(df['type'].value_counts())
    print(df['disabilities_included'].unique())
    print(df['disabilities_included'].value_counts())

if __name__ == "__main__":
    # Filepath of the csv data file (you may have used importlib.resources rather than pathlib.Path)
    paralympics_csv = Path(__file__).parent / "data" / "paralympics_raw.csv"

    # Read the data from the file into a Pandas dataframe
    events_csv_df = pd.read_csv(paralympics_csv)
   
    # Call the function named 'describe_dataframe' - you may have a different name for your function
    #describe_dataframe(events_csv_df)

    identifying_values(events_csv_df)