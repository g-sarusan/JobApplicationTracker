from applications import add_application
from datetime import date
import csv 

def import_from_csv():
    with open("Job_Application_Tracker.csv", mode="r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        for row in reader: 
            print("Processing:", row["company"])
            company = row["company"].strip()
            role = row["role"].strip()
            resume_name = row["resume_name"].strip()
            resume_family = row["resume_family"].strip()
            source = row["source"].strip()
            applied_at = date.fromisoformat(row["applied_at"].strip())
            url = row["url"].strip()

            add_application(
                        company, 
                        role, 
                        resume_name,
                        resume_family,
                        source,
                        applied_at,
                        url
                    )

def main():
    print("\n--- Job Application Tracker ---")
    print("1. Add application manually")
    print("2. Import applications from CSV")
    print("3. Exit")

    choice = input("Select an option: ")
    if choice == "1":

        print("Enter values separated by commas:")
        print("Company, Role, Resume Name, Resume Family, Source, Date, Url")

        user_input = input("Enter application info: ")
        details = [item.strip() for item in user_input.split(",")]

        if len(details) != 7:
            print("Error: Please enter exactly seven values.")
            return
        
        company, role, resume_name, resume_family, source, applied_at, url = details
        applied_at = date.fromisoformat(applied_at)

        add_application(
            company, 
            role, 
            resume_name,
            resume_family,
            source,
            applied_at,
            url
        )

    elif choice == "2": 
        import_from_csv()

    elif choice == "3'":
        print("Exiting Tracker")


if __name__ == "__main__":
    main()
