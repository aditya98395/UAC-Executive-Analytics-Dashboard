from pathlib import Path
import pandas as pd

def load_data():

    base_path = Path(__file__).resolve().parent.parent

    file_path = base_path / "cleaned_data" / "UAC_Cleaned.csv"

    df = pd.read_csv(file_path)

    df["Date"] = pd.to_datetime(df["Date"])

    return df

def filter_data(df, start_date, end_date):
    """
    Filter the dataset using sidebar dates.
    """

    filtered_df = df[
        (df["Date"] >= pd.to_datetime(start_date))
        &
        (df["Date"] <= pd.to_datetime(end_date))
    ].copy()

    return filtered_df

import pandas as pd

def monthly_average(df):
    """
    Convert daily data to monthly average.
    """

    temp = df.copy()

    temp["Date"] = pd.to_datetime(temp["Date"])

    monthly_df = (
        temp
        .set_index("Date")
        .resample("ME")
        .mean(numeric_only=True)
        .reset_index()
    )

    return monthly_df

def resample_data(df, view_type):

    temp = df.copy()

    temp["Date"] = pd.to_datetime(temp["Date"])

    temp = temp.set_index("Date")

    if view_type == "Daily":
        result = temp

    elif view_type == "Weekly":
        result = temp.resample("W").mean(numeric_only=True)

    else:
        result = temp.resample("ME").mean(numeric_only=True)

    return result.reset_index()