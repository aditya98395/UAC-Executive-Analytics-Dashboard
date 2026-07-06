import streamlit as st
import pandas as pd
from utils import load_data, filter_data
from kpi import calculate_kpis
from insight import show_insights
from charts import(
    apprehended_chart,
    transferred_chart,
    hhs_chart,
    discharge_chart,
    transfer_efficiency_chart,
    discharge_efficiency_chart,
    throughput_chart,
    backlog_chart,
    pipeline_chart
    )
st.set_page_config(
    page_title="HHS Dashboard",
    layout="wide"
)
st.sidebar.title("Dashboard Filters")

st.sidebar.markdown("Select the date range for analysis.")

st.title("📊 UAC Executive Analytics Dashboard")

st.caption(
    """
Monitoring operational performance, care transitions,
and reunification outcomes for the Unaccompanied Alien Children Program.
"""
)

st.markdown("---")

df = load_data()

start_date = st.sidebar.date_input(
    "Start Date",
    value=df["Date"].min()
)

end_date = st.sidebar.date_input(
    "End Date",
    value=df["Date"].max()
)

filtered_df = filter_data(df, start_date, end_date)

st.sidebar.markdown("---")


st.subheader("📌 Operational Overview")
total_apprehended = filtered_df["Children apprehended and placed in CBP custody*"].sum()
total_transferred = filtered_df["Children transferred out of CBP custody"].sum()
total_discharged = filtered_df["Children discharged from HHS Care"].sum()
average_hhs = filtered_df["Children in HHS Care"].mean()
col1,col2, col3, col4= st.columns(4)
col1.metric(
    "Total Apprehended",
    f"{int(total_apprehended):,}"
)
col2.metric(
    "Total Transferred",
    f"{int(total_transferred):,}"
)

col3.metric(
    "Total Discharged",
    f"{int(total_discharged):,}"
)

col4.metric(
    "Average HHS Care",
    f"{average_hhs:.0f}"
) 

st.subheader("⚡ Process Performance Indicators")


filtered_df = calculate_kpis(filtered_df)

# Transfer Efficiency Change
latest_transfer = filtered_df.iloc[-1]["Transfer Efficiency"]
previous_transfer = filtered_df.iloc[-2]["Transfer Efficiency"]
transfer_change = latest_transfer - previous_transfer

# Discharge Efficiency Change
latest_discharge = filtered_df.iloc[-1]["Discharge Efficiency"]
previous_discharge = filtered_df.iloc[-2]["Discharge Efficiency"]
discharge_change = latest_discharge - previous_discharge

# Pipeline Throughput Change
latest_throughput = filtered_df.iloc[-1]["Pipeline Throughput"]
previous_throughput = filtered_df.iloc[-2]["Pipeline Throughput"]
throughput_change = latest_throughput - previous_throughput

# Backlog Change
latest_backlog = filtered_df.iloc[-1]["Backlog"]
previous_backlog = filtered_df.iloc[-2]["Backlog"]
backlog_change = latest_backlog - previous_backlog

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Transfer Efficiency",
        f"{latest_transfer:.2f}%",
        delta=f"{transfer_change:+.2f}%"
    )

with col2:
    st.metric(
        "Discharge Efficiency",
        f"{latest_discharge:.2f}%",
        delta=f"{discharge_change:+.2f}%"
    )

with col3:
    st.metric(
        "Pipeline Throughput",
        f"{latest_throughput:.2f}%",
        delta=f"{throughput_change:+.2f}%"
    )

with col4:
    st.metric(
        "Average Backlog",
        f"{latest_backlog:,.0f}",
        delta=f"{backlog_change:+,.2f}"
    )


st.subheader("📈 Operational Trends")
import plotly.express as px




col1, col2 = st.columns(2)

with col1:
    latest = filtered_df.iloc[-1]["Children apprehended and placed in CBP custody*"]
    previous = filtered_df.iloc[-2]["Children apprehended and placed in CBP custody*"]

    change = ((latest - previous) / previous) * 100

    st.metric(
        "Latest Apprehended",
        f"{latest:,.0f}",
        delta=f"{change:.2f}%"
    )

    st.plotly_chart(
        apprehended_chart(filtered_df),
        use_container_width=True
    )

with col2:
    latest = filtered_df.iloc[-1]["Children transferred out of CBP custody"]
    previous = filtered_df.iloc[-2]["Children transferred out of CBP custody"]

    change = ((latest - previous) / previous) * 100

    st.metric(
        "Latest Transferred",
        f"{latest:,.0f}",
        delta=f"{change:.2f}%"
    )

    st.plotly_chart(
        transferred_chart(filtered_df),
        use_container_width=True
    )

col3, col4 = st.columns(2)

with col3:
    latest_hhs = filtered_df.iloc[-1]["Children in HHS Care"]
    previous_hhs = filtered_df.iloc[-2]["Children in HHS Care"]


    change_hhs = ((latest_hhs - previous_hhs) / previous_hhs) * 100

    st.metric(
    "Latest in HHS Care",
    f"{latest_hhs:,.0f}",
    delta=f"{change_hhs:.2f}%"
)
    st.plotly_chart(
        hhs_chart(filtered_df),
        use_container_width=True
    )

with col4:
    latest_discharge = filtered_df.iloc[-1]["Children discharged from HHS Care"]
    previous_discharge = filtered_df.iloc[-2]["Children discharged from HHS Care"]

    change_discharge = ((latest_discharge - previous_discharge) / previous_discharge) * 100
    st.metric(
    "Latest HHS CARE Discharged",
    f"{latest_discharge:,.0f}",
    delta=f"{change_discharge:.2f}%"
)
    st.plotly_chart(
        discharge_chart(filtered_df),
        use_container_width=True
    )

st.subheader("📊 Process Performance Trends")



col1, col2 = st.columns(2)

with col1:
    st.plotly_chart(
        transfer_efficiency_chart(filtered_df),
        use_container_width=True
    )

with col2:
    st.plotly_chart(
        discharge_efficiency_chart(filtered_df),
        use_container_width=True
    )

col3, col4 = st.columns(2)

with col3:
    st.plotly_chart(
        throughput_chart(filtered_df),
        use_container_width=True
    )

with col4:
    st.plotly_chart(
        backlog_chart(filtered_df),
        use_container_width=True
    )

st.subheader("🔄 Pipeline Comparison")

st.plotly_chart(
    pipeline_chart(filtered_df),
    use_container_width=True
)

monthly = (
    filtered_df
    .groupby(filtered_df["Date"].dt.to_period("M"))
    .agg({
        "Transfer Efficiency":"mean",
        "Discharge Efficiency":"mean",
        "Pipeline Throughput":"mean",
        "Backlog":"mean"
    })
)

monthly.index = monthly.index.astype(str)

st.subheader("Monthly KPI Summary")

st.dataframe(monthly)

monthly_summary = (
    filtered_df
    .groupby(filtered_df["Date"].dt.to_period("M"))
    .agg({
        "Children apprehended and placed in CBP custody*":"sum",
        "Children transferred out of CBP custody":"sum",
        "Children discharged from HHS Care":"sum"
    })
)

csv = monthly_summary.to_csv().encode("utf-8")

st.download_button(
    "📥 Download Monthly Summary",
    csv,
    "monthly_summary.csv",
    "text/csv"
)
transfer_efficiency = filtered_df["Transfer Efficiency"].mean()

discharge_efficiency = filtered_df["Discharge Efficiency"].mean()

throughput = filtered_df["Pipeline Throughput"].mean()

average_backlog = filtered_df["Backlog"].mean()

show_insights(
    transfer_efficiency,
    discharge_efficiency,
    throughput,
    average_backlog
)

st.markdown("---")

st.caption(
    "Created by Aditya Dev Singh Sengar | Data Analytics Project | 2026"
)