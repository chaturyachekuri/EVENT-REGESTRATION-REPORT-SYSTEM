

from datetime import date

# FUNCTION 1: Load data from event.txt
def load_data():
    data = []
    try:
        with open("event.txt", "r") as f:
            for line in f:
                line = line.strip()
                if line == "":
                    continue
                parts = line.split(",")
                # Format: REG001, Tech Fest, Coding Contest, Chaturya, 100
                record = {
                    "id": parts[0].strip(),
                    "fest": parts[1].strip(),
                    "event": parts[2].strip(),
                    "name": parts[3].strip(),
                    "fee": int(parts[4].strip())
                }
                data.append(record)
    except FileNotFoundError:
        print("Error: event.txt file not found!")
    except Exception as e:
        print("Error while reading file:", e)
    return data

# FUNCTION 2: Calculate totals
def calculate_totals(data):
    try:
        if len(data) == 0:
            print("No data to calculate.")
            return

        total_reg = len(data)
        total_fee = 0
        event_count = {}

        for r in data:
            total_fee = total_fee + r["fee"]
            # Count per event
            if r["event"] in event_count:
                event_count[r["event"]] = event_count[r["event"]] + 1
            else:
                event_count[r["event"]] = 1

        print("\n----- TOTALS -----")
        print(f"Total Registrations : {total_reg}")
        print(f"Total Fee Collected : Rs. {total_fee}")
        print("\nCount Per Event:")
        for event, count in event_count.items():
            print(f"{event} : {count}")

    except Exception as e:
        print("Error in calculation:", e)

# FUNCTION 3: Generate report with date in filename
def generate_report(data):
    try:
        if len(data) == 0:
            print("No data to generate report.")
            return

        # Get today's date
        today = date.today()  # Example: 2026-12-10
        filename = f"Event_Report_{today}.txt"

        # Calculate totals for report
        total_reg = len(data)
        total_fee = sum(r["fee"] for r in data)

        event_count = {}
        for r in data:
            if r["event"] in event_count:
                event_count[r["event"]] = event_count[r["event"]] + 1
            else:
                event_count[r["event"]] = 1

        # Write report file - never overwrites old report because date is in name
        with open(filename, "w") as f:
            f.write("========================================\n")
            f.write(f"  EVENT REGISTRATION REPORT - {today}\n")
            f.write("========================================\n\n")
            f.write(f"Total Registrations : {total_reg}\n")
            f.write(f"Total Fee Collected : Rs. {total_fee}\n\n")
            f.write("Count Per Event:\n")
            for event, count in event_count.items():
                f.write(f"{event} : {count}\n")
            f.write("\n----------------------------------------\n")
            f.write("ID | Fest | Event | Student | Fee\n")
            f.write("----------------------------------------\n")
            for r in data:
                f.write(f"{r['id']} | {r['fest']} | {r['event']} | {r['name']} | Rs.{r['fee']}\n")
            f.write("\n--- End of Report ---\n")

        print(f"\nReport saved successfully as: {filename}")
        print("Old reports are safe, this is a new file.")

    except Exception as e:
        print("Error in generating report:", e)