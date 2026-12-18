
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Page Settings
st.set_page_config(
    page_title="Flight Delay Analysis",
    page_icon="✈️",
    layout="wide"
)

# Title
st.title("✈️ Flight Delay Analysis Dashboard")
st.write("Analyze and understand flight delays using Python.")

# Load Dataset
df = pd.read_csv("flights.csv")
df["Date"] = pd.to_datetime(df["Date"])

# Date Filter
st.header("📅 Date Filter")

col1, col2 = st.columns(2)

with col1:
    start_date = st.date_input(
        "Start Date",
        df["Date"].min().date()
    )

with col2:
    end_date = st.date_input(
        "End Date",
        df["Date"].max().date()
    )

if start_date > end_date:
    st.error("Start date cannot be after end date.")
    st.stop()

filtered_df = df[
    (df["Date"].dt.date >= start_date) &
    (df["Date"].dt.date <= end_date)
].copy()

# Airline Filter
st.header("🔍 Airline Filter")

airlines = st.multiselect(
    "Select Airlines",
    sorted(filtered_df["Airline"].unique()),
    default=sorted(filtered_df["Airline"].unique())
)

filtered_df = filtered_df[
    filtered_df["Airline"].isin(airlines)
].copy()

if filtered_df.empty:
    st.warning("No flight records found. Please change filters.")
    st.stop()

# Flight Summary
st.header("📊 Flight Summary")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Flights",
    len(filtered_df)
)

col2.metric(
    "Average Arrival Delay",
    f"{filtered_df['Arrival_Delay'].mean():.1f} min"
)

col3.metric(
    "Maximum Delay",
    f"{filtered_df['Arrival_Delay'].max()} min"
)

col4.metric(
    "Total Airlines",
    filtered_df["Airline"].nunique()
)

st.divider()

# Airline Average Delay
st.header("✈️ Airline-wise Average Delay")

airline_avg = filtered_df.groupby(
    "Airline", as_index=False
)["Arrival_Delay"].mean()

fig, ax = plt.subplots(figsize=(9, 5))

sns.barplot(
    data=airline_avg,
    x="Airline",
    y="Arrival_Delay",
    ax=ax
)

ax.set_title("Average Arrival Delay by Airline")
ax.set_xlabel("Airline")
ax.set_ylabel("Average Delay (Minutes)")

st.pyplot(fig)
plt.close(fig)

# Delay Insights
st.header("💡 Delay Insights")

worst_airline = airline_avg.loc[
    airline_avg["Arrival_Delay"].idxmax()
]

best_airline = airline_avg.loc[
    airline_avg["Arrival_Delay"].idxmin()
]

col1, col2 = st.columns(2)

col1.metric(
    "Highest Average Delay",
    worst_airline["Airline"],
    f"{worst_airline['Arrival_Delay']:.1f} min"
)

col2.metric(
    "Lowest Average Delay",
    best_airline["Airline"],
    f"{best_airline['Arrival_Delay']:.1f} min"
)

# Departure vs Arrival Delay
st.header("📈 Departure vs Arrival Delay")

fig, ax = plt.subplots(figsize=(9, 5))

sns.scatterplot(
    data=filtered_df,
    x="Departure_Delay",
    y="Arrival_Delay",
    hue="Airline",
    ax=ax
)

ax.set_title("Departure Delay vs Arrival Delay")

st.pyplot(fig)
plt.close(fig)

# Delay Distribution
st.header("📊 Flight Delay Distribution")

fig, ax = plt.subplots(figsize=(9, 5))

sns.histplot(
    data=filtered_df,
    x="Arrival_Delay",
    bins=8,
    kde=True,
    ax=ax
)

ax.set_xlabel("Arrival Delay (Minutes)")
ax.set_ylabel("Number of Flights")

st.pyplot(fig)
plt.close(fig)

# On Time vs Delayed
st.header("⏱️ On-Time vs Delayed Flights")

on_time = (
    filtered_df["Arrival_Delay"] <= 15
).sum()

delayed = (
    filtered_df["Arrival_Delay"] > 15
).sum()

fig, ax = plt.subplots(figsize=(7, 4))

ax.bar(
    ["On-Time", "Delayed"],
    [on_time, delayed]
)

ax.set_ylabel("Number of Flights")
ax.set_title("On-Time vs Delayed Flights")

st.pyplot(fig)
plt.close(fig)

# Flight Records
st.header("📋 Flight Records")

st.dataframe(
    filtered_df,
    use_container_width=True
)

# Download CSV
st.header("📥 Download Flight Data")

csv = filtered_df.to_csv(
    index=False
).encode("utf-8")

st.download_button(
    label="Download CSV",
    data=csv,
    file_name="flight_analysis.csv",
    mime="text/csv"
)

# Footer
st.divider()

st.caption(
    "Flight Delay Analysis | Python | Pandas | "
    "Matplotlib | Seaborn | Streamlit"
)
