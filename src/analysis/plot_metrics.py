import pandas as pd
import matplotlib.pyplot as plt

# Load CSV
df = pd.read_csv("data/cloud_metrics.csv")

# Convert timestamp column
df["timestamp"] = pd.to_datetime(df["timestamp"])

# CPU Chart
plt.figure(figsize=(10,5))
plt.plot(df["timestamp"], df["cpu"])
plt.title("CPU Usage Trend")
plt.xlabel("Time")
plt.ylabel("CPU %")
plt.tight_layout()
plt.savefig("dashboard/cpu_usage.png")

# Memory Chart
plt.figure(figsize=(10,5))
plt.plot(df["timestamp"], df["memory"])
plt.title("Memory Usage Trend")
plt.xlabel("Time")
plt.ylabel("Memory %")
plt.tight_layout()
plt.savefig("dashboard/memory_usage.png")

# Disk Chart
plt.figure(figsize=(10,5))
plt.plot(df["timestamp"], df["disk"])
plt.title("Disk Usage Trend")
plt.xlabel("Time")
plt.ylabel("Disk %")
plt.tight_layout()
plt.savefig("dashboard/disk_usage.png")

print("Dashboard charts created successfully!")