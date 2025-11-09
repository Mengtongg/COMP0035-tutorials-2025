import pandas as pd
#import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

paralympics_csv = Path(__file__).parent / "data" / "paralympics_raw.csv"

# Read the data from the file into a Pandas dataframe
df = pd.read_csv(paralympics_csv)
num = df.select_dtypes(include="number")

#df = pd.DataFrame(np.random.rand(10, 5), columns=["A", "B", "C", "D", "E"])
num.boxplot()
plt.show()

if "sports" in num.columns:
    num[["sports"]].boxplot()
    plt.title("Sports (box plot)")
    plt.show()

def plot_timeseries(df: pd.DataFrame):
    if {"start", "participants"}.issubset(df.columns):
        df_sort = df.sort_values("start")
        df_sort.plot(x="start", y="participants", kind="line", 
                     title="Participants over time", xlabel="Start", ylabel="Participants")
        plt.show()

    
if __name__ == "__main__":
    plot_timeseries(df)