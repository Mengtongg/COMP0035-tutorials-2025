from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

paralympics_csv = Path(__file__).parent / "data" / "paralympics_raw.csv"

# Read the data from the file into a Pandas dataframe
df = pd.read_csv(paralympics_csv)

# Create a histogram of the DataFrame
df.hist()

# Show the plot
plt.show()

# Show the plot
plt.show()

# Save plot (may prefer this to showing the plot)
plt.savefig('sample_plot.png')