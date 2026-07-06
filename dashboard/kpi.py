import pandas as pd


def calculate_kpis(filtered_df):

    # -----------------------------
    # Process Performance KPIs
    # -----------------------------

    filtered_df["Transfer Efficiency"] = (
        filtered_df["Children transferred out of CBP custody"]
        /
        filtered_df["Children in CBP custody"]
    ) * 100

    filtered_df["Discharge Efficiency"] = (
        filtered_df["Children discharged from HHS Care"]
        /
        filtered_df["Children in HHS Care"]
    ) * 100

    filtered_df["Pipeline Throughput"] = (
        filtered_df["Children discharged from HHS Care"]
        /
        filtered_df["Children apprehended and placed in CBP custody*"]
    ) * 100

    filtered_df["Backlog"] = (
        filtered_df["Children in CBP custody"]
        +
        filtered_df["Children in HHS Care"]
    )

    return filtered_df