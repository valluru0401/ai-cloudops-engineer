import random
import csv
from datetime import datetime, timedelta

with open("data/cloud_metrics.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow([
        "timestamp",
        "cpu",
        "memory",
        "disk"
    ])

    current_time = datetime.now()

    for i in range(1000):

        timestamp = current_time + timedelta(minutes=i)

        cpu = random.randint(10, 100)
        memory = random.randint(20, 100)
        disk = random.randint(30, 100)

        writer.writerow([
            timestamp,
            cpu,
            memory,
            disk
        ])

print("1000 cloud metrics generated successfully!")