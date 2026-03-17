import pandas as pd
import os
from datetime import datetime, timedelta

def generate_sample_data(output_dir="sample_data"):
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    # 1. Resource Data
    resources = [
        {"name": "Alice Smith", "email": "alice@example.com", "role": "Developer"},
        {"name": "Bob Johnson", "email": "bob@example.com", "role": "Designer"},
        {"name": "Charlie Brown", "email": "charlie@example.com", "role": "Project Manager"}
    ]
    pd.DataFrame(resources).to_excel(os.path.join(output_dir, "resources.xlsx"), index=False)

    # 2. Company Timesheet
    dates = [datetime(2024, 1, 1) + timedelta(days=i) for i in range(5)]
    company_ts = []
    for res in resources:
        for d in dates:
            company_ts.append({"date": d, "email": res["email"], "hours": 8, "status": "Worked"})
    pd.DataFrame(company_ts).to_excel(os.path.join(output_dir, "company_timesheet.xlsx"), index=False)

    # 3. Client Timesheet (with some discrepancies)
    client_ts = []
    for res in resources:
        for d in dates:
            hours = 8 if res["name"] != "Bob Johnson" else 7.5 # Discrepancy for Bob
            client_ts.append({"date": d, "email": res["email"], "hours": hours, "status": "Approved"})
    pd.DataFrame(client_ts).to_excel(os.path.join(output_dir, "client_timesheet.xlsx"), index=False)

    # 4. Invoice Data
    invoices = [
        {"date": datetime(2024, 1, 31), "email": "alice@example.com", "amount": 5000, "status": "Sent"},
        {"date": datetime(2024, 1, 31), "email": "bob@example.com", "amount": 4500, "status": "Sent"},
        {"date": datetime(2024, 1, 31), "email": "charlie@example.com", "amount": 6000, "status": "Sent"}
    ]
    pd.DataFrame(invoices).to_excel(os.path.join(output_dir, "invoices.xlsx"), index=False)

    # 5. Payment Data
    payments = [
        {"date": datetime(2024, 2, 15), "email": "alice@example.com", "amount": 5000},
        {"date": datetime(2024, 2, 15), "email": "bob@example.com", "amount": 4000} # Bob paid less
        # Charlie not paid yet
    ]
    pd.DataFrame(payments).to_excel(os.path.join(output_dir, "payments.xlsx"), index=False)

    print(f"Sample data generated in '{output_dir}/' directory.")

if __name__ == "__main__":
    generate_sample_data()
