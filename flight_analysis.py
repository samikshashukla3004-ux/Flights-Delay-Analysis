
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load Dataset
df = pd.read_csv("flights.csv")

# Basic Analysis
print("\n===== FLIGHT DELAY ANALYSIS =====")

print("\nTotal Flights:", len(df))

print("\nAverage Arrival Delay:")
print(df["Arrival_Delay"].mean())

print("\nAirline-wise Average Delay:")
airline_avg = df.groupby("Airline")["Arrival_Delay"].mean()
print(airline_avg)

print("\nMaximum Arrival Delay:")
print(df["Arrival_Delay"].max())

print("\nMinimum Arrival Delay:")
print(df["Arrival_Delay"].min())

# Graph 1: Airline-wise Average Delay
plt.figure(figsize=(8, 5))

sns.barplot(
    data=df,
    x="Airline",
    y="Arrival_Delay",
    estimator="mean"
)

plt.title("Airline-wise Average Flight Delay")
plt.xlabel("Airline")
plt.ylabel("Average Arrival Delay (Minutes)")
plt.tight_layout()
plt.savefig("airline_delay.png")
plt.close()

# Graph 2: Departure vs Arrival Delay
plt.figure(figsize=(8, 5))

sns.scatterplot(
    data=df,
    x="Departure_Delay",
    y="Arrival_Delay",
    hue="Airline"
)

plt.title("Departure vs Arrival Delay")
plt.xlabel("Departure Delay (Minutes)")
plt.ylabel("Arrival Delay (Minutes)")
plt.tight_layout()
plt.savefig("departure_arrival.png")
plt.close()

# Graph 3: Delay Distribution
plt.figure(figsize=(8, 5))

sns.histplot(
    data=df,
    x="Arrival_Delay",
    bins=8,
    kde=True
)

plt.title("Flight Arrival Delay Distribution")
plt.xlabel("Arrival Delay (Minutes)")
plt.ylabel("Number of Flights")
plt.tight_layout()
plt.savefig("delay_distribution.png")
plt.close()

print("\nAll graphs created successfully!")
