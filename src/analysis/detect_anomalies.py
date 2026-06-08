import pandas as pd

df = pd.read_csv("data/cloud_metrics.csv")

cpu_alerts = df[df["cpu"] > 80]
memory_alerts = df[df["memory"] > 85]
disk_alerts = df[df["disk"] > 90]

print("ANOMALY REPORT")
print("------------------")

print(f"High CPU Alerts: {len(cpu_alerts)}")
print(f"High Memory Alerts: {len(memory_alerts)}")
print(f"High Disk Alerts: {len(disk_alerts)}")