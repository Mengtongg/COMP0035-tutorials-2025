from pathlib import Path
import pandas as pd

project_root = Path(__file__).parent
csv_file = project_root / 'data' / 'example.csv'

print("CSV path:", csv_file)
df = pd.read_csv(csv_file)
print(df)
