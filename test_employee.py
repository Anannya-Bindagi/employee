#test_employee.py
import pytest
from employee import get_employee_details

def test_get_employee_details():
    #sample data
    name = "Anannya"
    emp_id = "101"
    department = "IT"
    salary = "50000"
    #expected result
    expected_output = (
             f"Employee Name: {name}, ID: {emp_id}, Department: {department}, Salary: {salary}"
    )
    #assertion
    assert get_employee_details(name, emp_id, department, salary) == expected_output
    