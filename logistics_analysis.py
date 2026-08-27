import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("logistics_delivery_dataset.csv")

# Basic information
print("First 5 rows:")
print(df.head())

print("\nDataset shape:", df.shape)
print("\nMissing values:")
print(df.isnull().sum())

# KPI 1: On-time delivery rate
on_time_rate = (df["Delivery_Status"] == "On Time").mean() * 100
print(f"\nOn-Time Delivery Rate: {on_time_rate:.2f}%")

# KPI 2: Average delivery time
avg_delivery_time = df["Delivery_Time_hr"].mean()
print(f"Average Delivery Time: {avg_delivery_time:.2f} hours")

# KPI 3: Average transportation cost
avg_cost = df["Transportation_Cost"].mean()
print(f"Average Transportation Cost: ₹{avg_cost:.2f}")

# KPI 4: Vehicle utilization
df["Vehicle_Utilization_%"] = (
    df["Load_Weight_kg"] / df["Vehicle_Capacity_kg"] * 100
)
avg_utilization = df["Vehicle_Utilization_%"].mean()
print(f"Average Vehicle Utilization: {avg_utilization:.2f}%")

# KPI 5: Delay rate
delay_rate = (df["Delivery_Status"] == "Delayed").mean() * 100
print(f"Delivery Delay Rate: {delay_rate:.2f}%")

# Delayed deliveries by destination
print("\nDelayed deliveries by destination:")
print(df[df["Delivery_Status"] == "Delayed"]["Destination"].value_counts())

# Visualizations
df["Delivery_Status"].value_counts().plot(kind="bar")
plt.title("Delivery Status")
plt.xlabel("Status")
plt.ylabel("Number of Deliveries")
plt.tight_layout()
plt.show()

df.groupby("Vehicle_Type")["Transportation_Cost"].mean().plot(kind="bar")
plt.title("Average Transportation Cost by Vehicle Type")
plt.xlabel("Vehicle Type")
plt.ylabel("Average Cost")
plt.tight_layout()
plt.show()
