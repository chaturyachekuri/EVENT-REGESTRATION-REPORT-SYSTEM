

from report import load_data, calculate_totals, generate_report

def show_all(data):
    try:
        if len(data) == 0:
            print("No registrations found.")
            return
        print("\n----- ALL REGISTRATIONS -----")
        print("ID | Fest | Event | Student | Fee")
        print("---------------------------------")
        for r in data:
            print(f"{r['id']} | {r['fest']} | {r['event']} | {r['name']} | Rs.{r['fee']}")
    except Exception as e:
        print("Error in showing data:", e)

def main():
    print("===================================")
    print(" EVENT REGISTRATION REPORT SYSTEM")
    print(" Roll No: 26TEU06R018 - Chaturya")
    print("===================================")

    data = load_data()

    while True:
        print("\n----- MENU -----")
        print("1. View All Registrations")
        print("2. Show Totals")
        print("3. Generate Report")
        print("4. Exit")

        try:
            choice = int(input("Enter your choice (1-4): "))
        except ValueError:
            print("Please enter a number from 1 to 4 only!")
            continue

        if choice == 1:
            show_all(data)
        elif choice == 2:
            calculate_totals(data)
        elif choice == 3:
            generate_report(data)
        elif choice == 4:
            print("Thank you! Exiting...")
            break
        else:
            print("Invalid choice! Please enter 1 to 4.")

# Program starts here
main()