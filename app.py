
import streamlit as st
import pandas as pd
import plotly.express as px

# --------------------------------------------------
# 1. PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Zippto | Night Delivery Analysis",
    page_icon="🌙",
    layout="wide"
)

# --------------------------------------------------
# 2. HEADER
# --------------------------------------------------

st.title("🌙 Zippto – Midnight Free Delivery Experiment")

st.markdown(
    "### Business Performance & Experiment Analysis"
)

st.caption(
    "Experiment Period: 28 September – November 2026 | "
    "Night Window: 12 AM – 4 AM IST"
)

st.divider()

# --------------------------------------------------
# 3. EXECUTIVE SUMMARY
# --------------------------------------------------

st.subheader("Executive Summary")

st.write(
    "This analysis evaluates whether midnight free delivery "
    "increased customer ordering activity while maintaining "
    "contribution margin."
)

# --------------------------------------------------
# 4. EXPERIMENT OVERVIEW
# --------------------------------------------------

st.subheader("Experiment Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Assigned Customers",
    "42,000"
)

col2.metric(
    "Night Order Frequency Lift",
    "+14.85%"
)

col3.metric(
    "Conversion Difference",
    "+0.35 pp"
)

col4.metric(
    "Conversion P-value",
    "0.3773"
)

st.divider()

# --------------------------------------------------
# 5. CONTROL VS FREE DELIVERY
# --------------------------------------------------

st.subheader("Control vs Free Delivery")

comparison = pd.DataFrame({
    "Metric": [
        "Assigned Customers",
        "Night Delivered Orders",
        "Conversion Rate",
        "Average Order Value",
        "Variable Contribution / Order"
    ],
    "Control": [
        20902,
        13589,
        "21.18%",
        "₹474.54",
        "₹61.99"
    ],
    "Free Delivery": [
        21098,
        15754,
        "21.53%",
        "₹475.54",
        "₹37.26"
    ]
})

st.dataframe(
    comparison,
    use_container_width=True,
    hide_index=True
)

# --------------------------------------------------
# 6. NIGHT ORDER FREQUENCY ANALYSIS
# --------------------------------------------------

st.markdown("#### Night Order Frequency Comparison")

orders_chart = pd.DataFrame({
    "Experiment Group": [
        "Control",
        "Free Delivery"
    ],
    "Orders per Assigned Customer": [
        13589 / 20902,
        15754 / 21098
    ]
})

fig_orders = px.bar(
    orders_chart,
    x="Experiment Group",
    y="Orders per Assigned Customer",
    color="Experiment Group",
    text="Orders per Assigned Customer",
    title="Night Orders per Assigned Customer"
)

fig_orders.update_traces(
    texttemplate="%{y:.3f}",
    textposition="outside"
)

fig_orders.update_layout(
    showlegend=False,
    height=400,
    yaxis_title="Orders per Assigned Customer",
    xaxis_title="Experiment Group"
)

st.plotly_chart(
    fig_orders,
    use_container_width=True
)

st.caption(
    "Free-delivery customers recorded approximately "
    "14.85% higher night order frequency than control customers."
)

st.divider()

# --------------------------------------------------
# 7. CONVERSION RATE ANALYSIS
# --------------------------------------------------

st.subheader("Conversion Rate Analysis")

conversion_chart = pd.DataFrame({
    "Experiment Group": [
        "Control",
        "Free Delivery"
    ],
    "Conversion Rate (%)": [
        21.18,
        21.53
    ]
})

fig_conversion = px.bar(
    conversion_chart,
    x="Experiment Group",
    y="Conversion Rate (%)",
    color="Experiment Group",
    text="Conversion Rate (%)",
    title="Conversion Rate Comparison",
    range_y=[0, 25]
)

fig_conversion.update_traces(
    texttemplate="%{y:.2f}%",
    textposition="outside"
)

fig_conversion.update_layout(
    showlegend=False,
    height=400,
    yaxis_title="Conversion Rate (%)",
    xaxis_title="Experiment Group"
)

st.plotly_chart(
    fig_conversion,
    use_container_width=True
)

st.info(
    "Conversion increased by 0.35 percentage points, "
    "but the result was not statistically significant "
    "(p-value = 0.3773)."
)

st.divider()

# --------------------------------------------------
# 8. CONTRIBUTION MARGIN ANALYSIS
# --------------------------------------------------

st.subheader("Contribution Margin Analysis")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Control Contribution / Order",
    "₹61.99"
)

col2.metric(
    "Free Delivery Contribution / Order",
    "₹37.26"
)

col3.metric(
    "Contribution Difference",
    "-₹24.73",
    delta="-39.9%",
    delta_color="inverse"
)

margin_chart = pd.DataFrame({
    "Experiment Group": [
        "Control",
        "Free Delivery"
    ],
    "Contribution per Order (₹)": [
        61.99,
        37.26
    ]
})

fig_margin = px.bar(
    margin_chart,
    x="Experiment Group",
    y="Contribution per Order (₹)",
    color="Experiment Group",
    text="Contribution per Order (₹)",
    title="Variable Contribution per Order"
)

fig_margin.update_traces(
    texttemplate="₹%{y:.2f}",
    textposition="outside"
)

fig_margin.update_layout(
    showlegend=False,
    height=400,
    yaxis_title="Contribution per Order (₹)",
    xaxis_title="Experiment Group"
)

st.plotly_chart(
    fig_margin,
    use_container_width=True
)

st.caption(
    "Contribution figures represent variable contribution "
    "before fixed night-store costs."
)

st.divider()

# --------------------------------------------------
# 9. STATISTICAL FINDINGS
# --------------------------------------------------

st.subheader("Statistical Findings")

with st.expander(
    "Conversion Rate Analysis",
    expanded=True
):

    st.write(
        "The free-delivery group achieved a 0.35 "
        "percentage-point higher conversion rate. "
        "However, the result was not statistically significant "
        "(p-value = 0.3773)."
    )

    st.write(
        "Therefore, there is insufficient statistical evidence "
        "to conclude that free delivery improved conversion."
    )

with st.expander("Order Frequency Analysis"):

    st.write(
        "The free-delivery group recorded approximately "
        "14.85% higher night order frequency than the control group."
    )

    st.write(
        "The Mann–Whitney test showed a statistically significant "
        "difference (p-value = 0.016)."
    )

    st.write(
        "This indicates a difference in customer-level order "
        "frequency distributions, but does not by itself establish "
        "that the offer caused the entire increase."
    )

st.divider()

# --------------------------------------------------
# 10. BUSINESS RECOMMENDATION
# --------------------------------------------------

st.subheader("Business Recommendation")

st.error(
    "Do not proceed with a broad rollout of midnight free delivery "
    "based on the current results."
)

st.markdown("""
Although the free-delivery group achieved a **14.85% increase**
in night order frequency, conversion improvement was not
statistically significant (**p-value: 0.3773**).

Additionally, variable contribution per order decreased from
**₹61.99** in the control group to **₹37.26** in the free-delivery group.

### Recommended Actions

- Conduct a targeted free-delivery experiment.
- Test minimum order value conditions.
- Identify customer segments with higher profitability.
- Evaluate incremental contribution before wider implementation.
""")

st.divider()

# --------------------------------------------------
# 11. FOOTER
# --------------------------------------------------

st.caption(
    "Zippto Midnight Free Delivery Experiment | "
    "Python | SQL | Streamlit | Statistical Testing"
)
