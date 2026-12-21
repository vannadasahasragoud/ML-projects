import streamlit as st
import pandas as pd
import plotly.express as px
from textblob import TextBlob

# Page configuration
st.set_page_config(page_title="Sales Sentiment Analysis",
                   page_icon="📊",
                   layout="wide")

st.title("📊 Sales Sentiment Analysis Dashboard")
st.write("Analyze customer reviews and sales performance")

# Sample Sales Dataset
data = {
    "Product": [
        "Laptop", "Mobile", "Headphones", "Laptop",
        "Mobile", "Tablet", "Headphones", "Tablet",
        "Laptop", "Mobile", "Tablet", "Headphones",
        "Laptop", "Mobile", "Tablet"
    ],

    "Region": [
        "South", "North", "East", "West", "South",
        "North", "East", "West", "South", "North",
        "East", "West", "South", "North", "East"
    ],

    "Sales": [
        50000, 30000, 15000, 45000, 25000,
        20000, 12000, 18000, 55000, 35000,
        22000, 14000, 60000, 28000, 25000
    ],

    "Customer_Review": [
        "Excellent product and very good quality",
        "Very bad product and poor service",
        "Good sound quality and nice experience",
        "I am very happy with this laptop",
        "Worst mobile phone, not worth buying",
        "Amazing tablet with great features",
        "Average product, nothing special",
        "Very useful and easy to use",
        "Fantastic performance and excellent battery",
        "Poor quality and disappointing experience",
        "Good product at reasonable price",
        "Not satisfied with the product",
        "Excellent performance and great value",
        "Amazing phone, I love it",
        "Product is okay, average experience"
    ]
}

df = pd.DataFrame(data)

# Sentiment Analysis Function
def get_sentiment(review):
    polarity = TextBlob(review).sentiment.polarity

    if polarity > 0:
        return "Positive"
    elif polarity < 0:
        return "Negative"
    else:
        return "Neutral"

# Apply Sentiment Analysis
df["Sentiment"] = df["Customer_Review"].apply(get_sentiment)

# Sidebar
st.sidebar.header("Dashboard Filters")

product = st.sidebar.selectbox(
    "Select Product",
    ["All"] + list(df["Product"].unique())
)

if product != "All":
    filtered_df = df[df["Product"] == product]
else:
    filtered_df = df

# Metrics
st.subheader("Sales Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Sales", f"₹{filtered_df['Sales'].sum():,}")
col2.metric("Total Products Sold", len(filtered_df))
col3.metric("Positive Reviews",
            len(filtered_df[filtered_df["Sentiment"] == "Positive"]))
col4.metric("Negative Reviews",
            len(filtered_df[filtered_df["Sentiment"] == "Negative"]))

# Sentiment Distribution
st.subheader("Customer Sentiment Distribution")

sentiment_count = filtered_df["Sentiment"].value_counts().reset_index()
sentiment_count.columns = ["Sentiment", "Count"]

fig1 = px.pie(
    sentiment_count,
    names="Sentiment",
    values="Count",
    title="Positive, Negative and Neutral Reviews",
    hole=0.4
)

st.plotly_chart(fig1, use_container_width=True)

# Sales by Product
st.subheader("Sales by Product")

sales_data = filtered_df.groupby("Product")["Sales"].sum().reset_index()

fig2 = px.bar(
    sales_data,
    x="Product",
    y="Sales",
    color="Product",
    title="Product-wise Sales"
)

st.plotly_chart(fig2, use_container_width=True)

# Sentiment by Product
st.subheader("Sentiment Analysis by Product")

fig3 = px.histogram(
    filtered_df,
    x="Product",
    color="Sentiment",
    barmode="group",
    title="Product-wise Customer Sentiment"
)

st.plotly_chart(fig3, use_container_width=True)

# Customer Reviews
st.subheader("Customer Reviews and Sentiment")

st.dataframe(filtered_df, use_container_width=True)

# Download Dataset
csv = filtered_df.to_csv(index=False)

st.download_button(
    label="Download Sales Sentiment Report",
    data=csv,
    file_name="sales_sentiment_report.csv",
    mime="text/csv"
)

# Custom Review Analysis
st.subheader("Analyze Your Own Customer Review")

review = st.text_area("Enter Customer Review")

if st.button("Analyze Sentiment"):
    if review.strip():
        sentiment = get_sentiment(review)

        if sentiment == "Positive":
            st.success("Sentiment: Positive 😊")
        elif sentiment == "Negative":
            st.error("Sentiment: Negative 😞")
        else:
            st.info("Sentiment: Neutral 😐")
    else:
        st.warning("Please enter a customer review.")