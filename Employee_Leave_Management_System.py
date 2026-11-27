from datetime import datetime

# Nested dictionary to store employee details and leave balances
employees = {
    "E101": {
        "name": "Amit",
        "Casual": 12,
        "Sick": 10,
        "Earned": 15
    }
}


def apply_leave():
    emp_id = input("Enter Employee ID: ").strip().upper()
    if emp_id not in employees:
        print("Invalid Employee ID.")
        return

    leave_type = input("Enter Leave Type (Casual/Sick/Earned): ").strip().capitalize()
    if leave_type not in ["Casual", "Sick", "Earned"]:
        print("Invalid Leave Type. Choose Casual, Sick, or Earned.")
        return

    from_str = input("Enter From Date (YYYY-MM-DD): ").strip()
    to_str = input("Enter To Date (YYYY-MM-DD): ").strip()

    # Parse and validate date format
    try:
        from_date = datetime.strptime(from_str, "%Y-%m-%d")
        to_date = datetime.strptime(to_str, "%Y-%m-%d")
    except ValueError:
        print("Invalid date format. Please use YYYY-MM-DD.")
        return

    # Validate date order
    if to_date < from_date:
        print("Invalid dates. To-date cannot be before from-date.")
        return

    # Calculate inclusive number of days
    days = (to_date - from_date).days + 1
    available = employees[emp_id][leave_type]

    # Approve or reject leave
    if days <= available:
        employees[emp_id][leave_type] -= days
        print(f"Leave approved: {days} days {leave_type} | Balance {leave_type}: {employees[emp_id][leave_type]}")
    else:
        print(f"Leave rejected. Requested: {days} days | Available: {available} days")


def view_balance():
    emp_id = input("Enter Employee ID: ").strip().upper()
    if emp_id not in employees:
        print("Invalid Employee ID.")
        return

    emp = employees[emp_id]
    print(f"Casual: {emp['Casual']} | Sick: {emp['Sick']} | Earned: {emp['Earned']}")


def main():
    while True:
        print("\n--- Employee Leave Management System ---")
        print("1. Apply Leave")
        print("2. View Balance")
        print("3. Exit")

        choice = input("Enter your choice (1-3): ").strip()

        if choice == "1":
            apply_leave()
        elif choice == "2":
            view_balance()
        elif choice == "3":
            print("Exiting...")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")


if __name__ == "__main__":
    main()
