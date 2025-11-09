import pandas as pd
from pathlib import Path
from importlib import resources

from activities import data

if __name__ == '__main__':
    path_para_raw = resources.files(data).joinpath("paralympics_raw.csv")

    cols = ['type', 'year', 'country', 'host', 'start', 'end', 'countries', 'events', 'sports',
            'participants_m', 'participants_f', 'participants']

    df_selected_cols = pd.read_csv(path_para_raw, usecols=cols)
    print(df_selected_cols)