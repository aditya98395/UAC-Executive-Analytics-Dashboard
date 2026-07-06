import streamlit as st


def show_insights(
    transfer_efficiency,
    discharge_efficiency,
    throughput,
    average_backlog
):

    st.subheader("💡 Business Insights")

    # ------------------------------
    # Transfer Efficiency
    # ------------------------------

    if transfer_efficiency < 70:
        st.warning(
            "⚠️ Transfer efficiency is below target. This may indicate delays in moving children from CBP to HHS."
        )
    else:
        st.success(
            "✅ Transfer efficiency is healthy."
        )

    # ------------------------------
    # Pipeline Throughput
    # ------------------------------

    if throughput < 70:
        st.warning(
            "⚠️ Pipeline throughput is lower than expected."
        )
    else:
        st.success(
            "✅ Pipeline throughput is healthy."
        )

    # ------------------------------
    # Backlog
    # ------------------------------

    if average_backlog > 15000:
        st.error(
            "🚨 High backlog detected. More operational capacity may be required."
        )
    else:
        st.success(
            "✅ Backlog is under control."
        )

    # ------------------------------
    # Discharge Efficiency
    # ------------------------------

    if discharge_efficiency < 10:
        st.warning(
            "⚠️ Discharge efficiency is low."
        )
    else:
        st.success(
            "✅ Discharge efficiency is healthy."
        )

    # ------------------------------
    # Executive Summary
    # ------------------------------

    st.subheader("📋 Executive Summary")

    st.info(f"""
### Key Findings

- **Transfer Efficiency:** {transfer_efficiency:.2f}%
- **Discharge Efficiency:** {discharge_efficiency:.2f}%
- **Pipeline Throughput:** {throughput:.2f}%
- **Average Backlog:** {average_backlog:,.0f}
""")

    # ------------------------------
    # Recommendations
    # ------------------------------

    st.subheader("📌 Recommendations")

    st.markdown("""
1. Improve transfer capacity during periods of high apprehensions.

2. Reduce backlog through faster case processing.

3. Increase discharge efficiency by improving sponsor placement.

4. Monitor KPIs weekly.

5. Use monthly summaries to support operational planning.
""")