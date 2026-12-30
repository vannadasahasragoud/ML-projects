
import streamlit as st
import csv
import io

# ----------------------------------
# PAGE CONFIGURATION
# ----------------------------------

st.set_page_config(
    page_title="TCS Quarterly Results Prediction",
    page_icon="📊",
    layout="wide"
)

st.title("📊 TCS 4th Quarterly Results Prediction")
st.subheader("Tata Consultancy Services")
st.write("Quarterly Financial Analysis and Prediction Dashboard")

st.divider()

# ----------------------------------
# HISTORICAL DATA
# ----------------------------------

# Illustrative sample data in ₹ Crores.
# Replace with verified TCS reported results
# before using the predictions as financial forecasts.

data = [
    ["Sep 2023", 59692, 15746, 11380],
    ["Dec 2023", 60583, 16388, 11097],
    ["Mar 2024", 61237, 17164, 12502],
    ["Jun 2024", 62613, 16662, 12105],
    ["Sep 2024", 64259, 16731, 11955],
    ["Dec 2024", 63973, 17034, 12444],
    ["Mar 2025", 64479, 16980, 12224],
    ["Jun 2025", 63437, 16875, 12819],
    ["Sep 2025", 65799, 17978, 12131],
    ["Dec 2025", 67087, 18269, 10720],
    ["Mar 2026", 70698, 19276, 13718],
    ["Jun 2026", 72275, 18556, 13420],
    ["Sep 2026", 73188, 18815, 13934]
]

quarters = [
    row[0] for row in data
]

revenue = [
    row[1] for row in data
]

operating_profit = [
    row[2] for row in data
]

net_profit = [
    row[3] for row in data
]

# ----------------------------------
# SIDEBAR FILTERS
# ----------------------------------

st.sidebar.title("Dashboard Filters")

selected_quarters = st.sidebar.multiselect(
    "Select Financial Quarters",
    quarters,
    default=quarters
)

filtered_data = [
    row for row in data
    if row[0] in selected_quarters
]

st.sidebar.info(
    "All financial values are in ₹ Crores."
)

# ----------------------------------
# HISTORICAL RESULTS
# ----------------------------------

st.header("1. Historical Quarterly Results")

if filtered_data:

    st.table({
        "Quarter": [r[0] for r in filtered_data],
        "Revenue": [r[1] for r in filtered_data],
        "Operating Profit": [r[2] for r in filtered_data],
        "Net Profit": [r[3] for r in filtered_data]
    })

else:
    st.warning("Please select at least one quarter.")

# ----------------------------------
# FINANCIAL PERFORMANCE
# ----------------------------------

st.header("2. Financial Performance")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Latest Revenue",
        f"₹{revenue[-1]:,} Cr"
    )

with col2:
    st.metric(
        "Operating Profit",
        f"₹{operating_profit[-1]:,} Cr"
    )

with col3:
    st.metric(
        "Net Profit",
        f"₹{net_profit[-1]:,} Cr"
    )

# ----------------------------------
# REVENUE ANALYSIS
# ----------------------------------

st.header("3. Revenue Analysis")

if filtered_data:

    st.line_chart({
        "Revenue": {
            row[0]: row[1]
            for row in filtered_data
        }
    })

# ----------------------------------
# OPERATING PROFIT ANALYSIS
# ----------------------------------

st.header("4. Operating Profit Analysis")

if filtered_data:

    st.line_chart({
        "Operating Profit": {
            row[0]: row[2]
            for row in filtered_data
        }
    })

# ----------------------------------
# NET PROFIT ANALYSIS
# ----------------------------------

st.header("5. Net Profit Analysis")

if filtered_data:

    st.bar_chart({
        "Net Profit": {
            row[0]: row[3]
            for row in filtered_data
        }
    })

# ----------------------------------
# LINEAR REGRESSION
# WITHOUT SCIKIT-LEARN
# ----------------------------------

def predict_next(values, future_index):

    x = list(range(len(values)))
    y = values

    n = len(x)

    mean_x = sum(x) / n
    mean_y = sum(y) / n

    numerator = sum(
        (x[i] - mean_x) * (y[i] - mean_y)
        for i in range(n)
    )

    denominator = sum(
        (x[i] - mean_x) ** 2
        for i in range(n)
    )

    if denominator == 0:
        return mean_y

    slope = numerator / denominator

    intercept = mean_y - slope * mean_x

    prediction = (
        intercept + slope * future_index
    )

    return prediction


# ----------------------------------
# Q4 FY2027 PREDICTION
# ----------------------------------

st.header("6. Q4 FY2027 Results Prediction")

st.write(
    "Prediction method: Simple Linear Regression"
)

# Sep 2026 is index 12.
# Dec 2026 is index 13.
# Mar 2027 is index 14 (Q4 FY2027).

future_index = 14

predicted_revenue = predict_next(
    revenue,
    future_index
)

predicted_operating = predict_next(
    operating_profit,
    future_index
)

predicted_profit = predict_next(
    net_profit,
    future_index
)

# ----------------------------------
# DISPLAY PREDICTIONS
# ----------------------------------

col1, col2, col3 = st.columns(3)

with col1:

    st.metric(
        "Predicted Revenue",
        f"₹{predicted_revenue:,.2f} Cr"
    )

with col2:

    st.metric(
        "Predicted Operating Profit",
        f"₹{predicted_operating:,.2f} Cr"
    )

with col3:

    st.metric(
        "Predicted Net Profit",
        f"₹{predicted_profit:,.2f} Cr"
    )

# ----------------------------------
# PREDICTION COMPARISON
# ----------------------------------

st.header("7. Prediction Comparison")

comparison = {
    "Financial Metric": [
        "Revenue",
        "Operating Profit",
        "Net Profit"
    ],

    "Predicted Amount": [
        round(predicted_revenue, 2),
        round(predicted_operating, 2),
        round(predicted_profit, 2)
    ]
}

st.table(comparison)

st.bar_chart({
    "Predicted Amount": {
        "Revenue": predicted_revenue,
        "Operating Profit": predicted_operating,
        "Net Profit": predicted_profit
    }
})

# ----------------------------------
# PROFIT MARGIN
# ----------------------------------

st.header("8. Predicted Profit Margin")

if predicted_revenue != 0:

    profit_margin = (
        predicted_profit / predicted_revenue
    ) * 100

    st.metric(
        "Net Profit Margin",
        f"{profit_margin:.2f}%"
    )

else:
    profit_margin = 0
    st.warning("Revenue prediction is zero.")

# ----------------------------------
# DOWNLOAD REPORT
# ----------------------------------

st.header("9. Download Prediction Report")

output = io.StringIO()

writer = csv.writer(output)

writer.writerow([
    "Financial Metric",
    "Q4 FY2027 Predicted Value"
])

writer.writerow([
    "Revenue",
    round(predicted_revenue, 2)
])

writer.writerow([
    "Operating Profit",
    round(predicted_operating, 2)
])

writer.writerow([
    "Net Profit",
    round(predicted_profit, 2)
])

writer.writerow([
    "Net Profit Margin (%)",
    round(profit_margin, 2)
])

st.download_button(
    label="📥 Download CSV Report",
    data=output.getvalue(),
    file_name="TCS_Q4_FY2027_Prediction.csv",
    mime="text/csv"
)

# ----------------------------------
# CONCLUSION
# ----------------------------------

st.divider()

st.header("10. Conclusion")

st.write("""
This dashboard analyzes historical TCS quarterly financial
performance and estimates Q4 FY2027 revenue, operating
profit and net profit using simple linear regression.

It provides financial charts, performance indicators,
prediction comparisons and downloadable reports.
""")

st.warning("""
The dataset above is illustrative sample data, not a
verified historical financial dataset. Predictions are
experimental estimates, not actual TCS results or
guaranteed financial forecasts.
""")

st.success(
    "TCS Quarterly Results Prediction Dashboard Completed!"
)
