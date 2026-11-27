# Employee Leave Management System

**PS No.:** 50  
**Language:** Python 3  
**Concepts Used:** Dictionaries, Conditions, Functions, Dates (`datetime` module)

## Problem Statement
A simple console-based Python application that manages employee leave requests. An employee can apply for a specific type of leave between two dates. The program calculates the total number of days (inclusive of both dates), validates the input, checks the available leave balance, and approves or rejects the request accordingly.

## Default Employee Data
The system is pre-loaded with the following employee record stored in a nested dictionary:
* **Employee ID:** `E101`
* **Name:** Amit
* **Yearly Leave Balance:**
  * **Casual:** 12 days
  * **Sick:** 10 days
  * **Earned:** 15 days

## Features
* **Apply for Leave:** Allows an employee to request Casual, Sick, or Earned leave by entering start and end dates (`YYYY-MM-DD`).
* **Input Validation:** Checks for valid Employee ID, leave type, date format, and ensures the To-date is not before the From-date.
* **Automatic Calculation & Approval:** Calculates inclusive leave days, approves the request if sufficient balance is available, and automatically deducts the approved days from the balance.
* **View Balance:** Displays the current remaining leave balance for an employee.

## Requirements
* Python 3.x (Uses only the built-in `datetime` module; no external libraries required).

## How to Run
1. Save the Python code in a file named `leave_management.py`.
2. Open your terminal or command prompt and navigate to the project folder.
3. Run the following command:
   ```bash
   python leave_management.py
   ```
4. Follow the on-screen menu options:
   * `1` - Apply Leave
   * `2` - View Balance
   * `3` - Exit

## Test Cases

| Test Case | Scenario | Input | Expected Output |
| :--- | :--- | :--- | :--- |
| **1** | Normal Input | Option: `1`, ID: `E101`, Type: `Casual`, From: `2026-12-10`, To: `2026-12-12` | `Leave approved: 3 days Casual \| Balance Casual: 9` |
| **2** | Boundary / Full Balance | Option: `1`, ID: `E101`, Type: `Casual`, From: `2026-11-02`, To: `2026-11-13` *(on fresh run)* | `Leave approved: 12 days Casual \| Balance Casual: 0` |
| **3** | Invalid Date Order | Option: `1`, ID: `E101`, Type: `Sick`, From: `2026-12-15`, To: `2026-12-10` | `Invalid dates. To-date cannot be before from-date.` |
| **4 (a)** | Insufficient Balance | Option: `1`, ID: `E101`, Type: `Casual`, From: `2027-01-01`, To: `2027-01-14` *(on fresh run)* | `Leave rejected. Requested: 14 days \| Available: 12 days` |
| **4 (b)** | View Balance | Option: `2`, ID: `E101` *(on fresh run)* | `Casual: 12 \| Sick: 10 \| Earned: 15` |

## Project Structure
```text
├── leave_management.py   # Main Python source code
└── README.md             # Project documentation
```