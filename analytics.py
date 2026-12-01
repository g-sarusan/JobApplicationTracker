import csv
from datetime import date


with open("Job_Application_Tracker.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        company = row["company"]
        role = row["role"]
        applied_at = date.fromisoformat(row["date"].strip())

        print(company, role, applied_at)