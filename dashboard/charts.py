import plotly.express as px
from utils import monthly_average, resample_data
# =====================================
# Operational Charts
# =====================================
def apprehended_chart(filtered_df):

   monthly_df = monthly_average(filtered_df)

   fig = px.line(
        monthly_df,
        x="Date",
        y="Children apprehended and placed in CBP custody*",
        title="Monthly Apprehensions",
        color_discrete_sequence=["#1f77b4"]
    )

   fig.update_traces(line=dict(width=3))

   fig.update_layout(
        height=380,
        template="plotly_dark",
        hovermode="x unified",
        xaxis_title="Month",
        yaxis_title="Children"
    )
    
   return fig


def transferred_chart(filtered_df):

    monthly_df = monthly_average(filtered_df)

    fig = px.line(
        monthly_df,
        x="Date",
        y="Children transferred out of CBP custody",
        title="Monthly Transfers",
        color_discrete_sequence=["#2ca02c"]
    )

    fig.update_traces(line=dict(width=3))

    fig.update_layout(
        height=380,
        template="plotly_dark",
        hovermode="x unified",
        xaxis_title="Month",
        yaxis_title="Children"
    )

    return fig


def hhs_chart(filtered_df):

    monthly_df = monthly_average(filtered_df)

    fig = px.area(
        monthly_df,
        x="Date",
        y="Children in HHS Care",
        title="Monthly HHS Care",
        color_discrete_sequence=["#d62728"]
    )

    fig.update_layout(
        height=380,
        template="plotly_dark",
        hovermode="x unified",
        xaxis_title="Month",
        yaxis_title="Children"
    )

    return fig

def discharge_chart(filtered_df):

    monthly_df = monthly_average(filtered_df)

    fig = px.line(
        monthly_df,
        x="Date",
        y="Children discharged from HHS Care",
        title="Monthly Discharges",
        color_discrete_sequence=["#ff7f0e"]
    )

    fig.update_traces(line=dict(width=3))

    fig.update_layout(
        height=380,
        template="plotly_dark",
        hovermode="x unified",
        xaxis_title="Month",
        yaxis_title="Children"
    )

    return fig



def transfer_efficiency_chart(filtered_df):



    fig = px.line(
        filtered_df,
        x="Date",
        y="Transfer Efficiency",
        title="Transfer Efficiency Trend",
        color_discrete_sequence=["#1f77b4"]
    )
    fig.update_layout(height=350)
    return fig


def discharge_efficiency_chart(filtered_df):

    fig = px.line(
        filtered_df,
        x="Date",
        y="Discharge Efficiency",
        title="Discharge Efficiency Trend",

        color_discrete_sequence=["#2ca02c"]

    )
    fig.update_layout(height=350)
    return fig


def throughput_chart(filtered_df):

    monthly_df = (
        filtered_df
        .set_index("Date")
        .resample("ME")
        .mean()
        .reset_index()
    )

    fig = px.bar(
        monthly_df,
        x="Date",
        y="Pipeline Throughput",
        title="Monthly Pipeline Throughput",
        color="Pipeline Throughput",
        color_continuous_scale="Viridis"
    )

    fig.update_layout(
        height=380,
        template="plotly_dark"
    )

    return fig


def backlog_chart(filtered_df):

    monthly_df = (
        filtered_df
        .set_index("Date")
        .resample("ME")
        .mean()
        .reset_index()
    )

    fig = px.area(
        monthly_df,
        x="Date",
        y="Backlog",
        title="Monthly Backlog",
        color_discrete_sequence=["#ff4d4d"]
    )

    fig.update_layout(
        height=380,
        template="plotly_dark",
        hovermode="x unified"
    )

    return fig


# =====================================
# Pipeline Comparison
# =====================================

def pipeline_chart(filtered_df):

    fig = px.line(
        filtered_df,
        x="Date",
        y=[

            "Children apprehended and placed in CBP custody*",
            "Children transferred out of CBP custody",
            "Children discharged from HHS Care"
        ],
        title="Pipeline Comparison"
    )
    fig.update_layout(height=500)
    return fig