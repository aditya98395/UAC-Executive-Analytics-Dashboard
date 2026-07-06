#live demo
https://uac-executive-analytics-dashboard-bxzbfzk6xykqxracdyzgzj.streamlit.app/

# 📊 UAC Executive Analytics Dashboard

A Data Analytics project that analyzes the operational performance of the **Unaccompanied Alien Children (UAC) Program** using Python, Pandas, Plotly, and Streamlit.

The dashboard transforms raw operational data into actionable business insights by measuring process efficiency, identifying bottlenecks, and monitoring the care pipeline from **CBP apprehension to HHS reunification**.

---

# 📌 Project Overview

The UAC Program is a multi-stage care and reunification pipeline involving:

- Apprehension and CBP Custody
- Transfer to HHS Care
- Medical Screening & Case Management
- Sponsor Placement & Reunification

Traditional reporting focuses on operational counts, while this project introduces **process-oriented analytics** through KPIs and interactive visualizations.

---

# 🎯 Problem Statement

While aggregate counts of children in custody are monitored, process efficiency metrics are largely absent.

This project answers key operational questions such as:

- How efficiently are children transferred from CBP to HHS?
- Are discharges keeping pace with new inflows?
- When do operational backlogs accumulate?
- Are placement outcomes improving over time?

---

# 🎯 Project Objectives

## Primary Objectives

- Measure CBP → HHS transfer efficiency
- Evaluate discharge performance
- Identify operational bottlenecks
- Monitor pipeline throughput

## Secondary Objectives

- Support faster reunification
- Improve case management workflows
- Provide data-driven policy insights

---

# 📂 Dataset

The dataset contains daily operational statistics including:

| Column | Description |
|---------|-------------|
| Date | Reporting date |
| Children apprehended and placed in CBP custody | Daily inflow |
| Children in CBP custody | Active CBP care load |
| Children transferred out of CBP custody | Transfer to HHS |
| Children in HHS Care | Active HHS care load |
| Children discharged from HHS Care | Sponsor placements |

---

# 📊 Key Performance Indicators (KPIs)

The dashboard calculates several business KPIs.

### Transfer Efficiency

Measures how efficiently children move from CBP to HHS.

Transfer Efficiency = Transfers ÷ Children in CBP Custody × 100

---

### Discharge Efficiency

Measures successful exits from HHS care.

Discharge Efficiency = Discharges ÷ Children in HHS Care × 100

---

### Pipeline Throughput

Measures overall movement through the system.

Pipeline Throughput = Discharges ÷ Apprehensions × 100

---

### Backlog

Measures children still within the operational pipeline.

Backlog = Children in CBP Custody + Children in HHS Care

---

# 📈 Dashboard Features

### Operational Overview

- Total Apprehended
- Total Transferred
- Total Discharged
- Average HHS Care

---

### Process Performance

- Transfer Efficiency
- Discharge Efficiency
- Pipeline Throughput
- Backlog

---

### Operational Trends

- Monthly Apprehensions
- Monthly Transfers
- Monthly HHS Care
- Monthly Discharges

---

### Process Performance Trends

- Transfer Efficiency Trend
- Discharge Efficiency Trend
- Pipeline Throughput Trend
- Backlog Trend

---

### Additional Analytics

- Pipeline Comparison
- Monthly KPI Summary
- Executive Business Insights
- Recommendations
- CSV Export

---

# 🛠 Technologies Used

- Python
- Pandas
- NumPy
- Plotly
- Streamlit
- VS Code

---

# 📁 Project Structure

```
UAC_Data_Analytics_Project/
│
├── cleaned_data/
│
├── dashboard/
│   ├── app.py
│   ├── charts.py
│   ├── kpi.py
│   ├── utils.py
│   ├── insight.py
│
├── notebook/
│
├── report/
│
├── presentation/
│
├── results/
│
├── requirements.txt
│
└── README.md
```



Install dependencies

```bash
pip install -r requirements.txt
```

Run the dashboard

```bash
streamlit run app.py
```

---

# 📸 Dashboard Screenshots

 ## Dashboard Overview

![alt text](<Screenshot 2026-07-06 104525.png>)

---

## Operational KPIs

![alt text](<Screenshot 2026-07-06 104921.png>) ![alt text](<Screenshot 2026-07-06 105004.png>)

---

## Process Performance

![alt text](<Screenshot 2026-07-06 105152.png>)

---

## Business Insights

![alt text](<Screenshot 2026-07-06 105346.png>)

---

# 📊 Business Insights

The dashboard enables stakeholders to:

- Monitor operational efficiency
- Identify delays in care transitions
- Detect increasing backlog
- Evaluate discharge performance
- Support operational planning

---

# ⚠ Limitations

The provided dataset contains national-level operational statistics.

Therefore, the dashboard can identify **when** bottlenecks occur but cannot determine **where** they occur because no geographic information (state, CBP sector, or HHS facility) is available.



---

# 📚 Learning Outcomes

This project demonstrates practical skills in:

- Data Cleaning
- Exploratory Data Analysis
- KPI Design
- Data Visualization
- Dashboard Development
- Business Analytics
- Streamlit Application Development

---

**Aditya Dev Singh Sengar**

