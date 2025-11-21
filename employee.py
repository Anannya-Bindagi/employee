def get_employee_details(name, emp_id, department, salary):
    """Return employee details as one formatted string."""
    return f"Employee Name: {name}, ID: {emp_id}, Department: {department}, Salary: {salary}"


if __name__ == "__main__":
    print("=== Employee Details Program ===")

    # Direct function call (as sir told)
    result = get_employee_details("Anannya", 101, "IT", 50000)

    print("\n=== Formatted Output ===")
    print(result)
