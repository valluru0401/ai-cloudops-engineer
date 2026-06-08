import pandas as pd

df = pd.read_csv("data/cloud_metrics.csv")

print("Cloud Metrics Analysis")
print("----------------------")

print(f"Total Records: {len(df)}")

print(f"Average CPU Usage: {df['cpu'].mean():.2f}%")
print(f"Maximum CPU Usage: {df['cpu'].max()}%")
print(f"Minimum CPU Usage: {df['cpu'].min()}%")

print(f"Average Memory Usage: {df['memory'].mean():.2f}%")
print(f"Average Disk Usage: {df['disk'].mean():.2f}%")