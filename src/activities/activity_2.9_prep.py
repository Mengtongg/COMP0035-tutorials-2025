import pandas as pd
from pathlib import Path
import matplotlib.pyplot as plt

# activity 2.10
#def prep_data(df: pd.DataFrame):
    # Example 1: Find a row/column that matches a certain condition using loc with a query or mask
    #df.loc[df.query("type == 'Summer'").index, 'type'] = 'summer' # query
    #df.loc[df['type'] == 'summer', 'type'] = 'Summer' # mask
    

    # Example 2: Find the index of the row using `query`, and then use `at` to update the value.
    # NB Assumes only 1 row matches the criteria, amend to loop through all matching indices if more than one result.
    #index = df.query("type == 'Summer'").index[0]
    #df.at[index, 'type'] = 'summer'

    # Example 3: Uses iloc which only works with integers so you need to find the row & column integer references first
    #row_pos = df.query("type == 'Summer'").index[0]
    #row_idx = df.index.get_loc(row_pos)
    #col_idx = df.columns.get_loc('type')
    #df.iloc[row_idx, col_idx] = 'summer'
    #return df

# activity 2.11
def prepared(df: pd.DataFrame):
    df.drop(columns=['URL', 'disabilities_included', 'highlights'], inplace=True)
    return df

# activity 2.12
def drop_missing_value(df: pd.DataFrame):
    df = df.drop(index= [0, 17, 31])
    df = df.reset_index(drop=True)

    mask_summer = df["type"].eq("Summer")
    df.loc[mask_summer, "type"] = df.loc[mask_summer, "type"].str.lower()

    mask_winter_space = df["type"].eq("winter ")
    df.loc[mask_winter_space, "type"] = df.loc[mask_winter_space, "type"].str.strip()
    return df

# activity 2.13
def change_datatypes(df: pd.DataFrame):
    columns_to_change= ['countries', 'events', 'participants_m', 'participants_f', 'participants']
    for i in columns_to_change:
        if i in df.columns:
            df[i] = df[i].astype('Int64')
    df['start'] = pd.to_datetime(df['start'], format='%d/%m/%Y')
    df['end'] = pd.to_datetime(df['end'], format='%d/%m/%Y')
    #df['end'] = df['end'].dt.tz_localize('Europe/London')
    return df

# activity 2.14
def new_column(df: pd.DataFrame):
    #df['duration'] = df['end'] - df['start']
    duration_values = (df['end'] - df['start']).dt.days.astype('Int64')
    df.insert(df.columns.get_loc('end') + 1, 'duration', duration_values)
    return df

# activity 2.15
def joining(events_df:pd.DataFrame, npc_df:pd.DataFrame):
    replacement_names = {
    'UK': 'Great Britain',
    'USA': 'United States of America',
    'Korea': 'Republic of Korea',
    'Russia': 'Russian Federation',
    'China': "People's Republic of China"}
    events_df['country'] = events_df['country'].replace(replacement_names)
    merged_df = events_df.merge(npc_df[["Code","Name"]], how='left', left_on='country', right_on='Name')
    return merged_df

# activity 2.17
def questions(saved_df:pd.DataFrame):
    pairs = saved_df[['year','host', 'country']]
    host_country = pairs.drop_duplicates().sort_values(by='year')

    trend = df.sort_values("year")
    trend.plot(x="year", y=["events"], kind="line",
               title="Events over time", xlabel="Year", ylabel="Count")
    plt.show()

    by_season = (df.groupby(["year","type"], as_index=False)["participants"].sum()
      .pivot(index="year", columns="type", values="participants")
      .sort_index())
    by_season.plot(kind="line", title="Participants by season", xlabel="Year", ylabel="Participants")
    plt.show()
    
    return host_country


if __name__ == "__main__":
    paralympics_csv = Path(__file__).parent / "data" / "paralympics_raw.csv"
    events_csv_df = pd.read_csv(paralympics_csv)
    npc_codes_df = pd.read_csv(Path(__file__).parent / "data" / "npc_codes.csv", encoding='utf-8', encoding_errors='ignore', usecols=['Code', 'Name'])
    
    #print(prep_data(events_csv_df)['type'].unique)
    #print(prepared(events_csv_df))
    #print(drop_missing_value(prepared(events_csv_df)).head(3))
    df = new_column(change_datatypes(drop_missing_value(prepared(events_csv_df))))
    #print(df.dtypes)                    # verify types changed
    #print(df['start'].unique)
    #print(df['end'].unique)

    # activity 2.16
    saved_df = joining(df,npc_codes_df)
    out_path = Path(__file__).parent / "data" / "out_activity_2_16.csv"
    saved_df.to_csv(out_path, index=False)  
    print(questions(saved_df))