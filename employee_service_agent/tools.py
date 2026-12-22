
# Sample employee records
EMPLOYEES = {
    "E1001": {
        "employee_id": "E1001",
        "name": "Rahul Sharma",
        "department": "Data Engineering",
        "designation": "Senior Data Engineer",
        "email": "rahul@example.com"
    },
    "E1002": {
        "employee_id": "E1002",
        "name": "Priya Verma",
        "department": "Human Resources",
        "designation": "HR Manager",
        "email": "priya@example.com"
    },
    "E1003": {
        "employee_id": "E1003",
        "name": "Amit Kumar",
        "department": "Finance",
        "designation": "Financial Analyst",
        "email": "amit@example.com"
    }
}


def get_employee_details(employee_id: str) -> dict:
    """
    Retrieve employee details using the employee ID.

    Args:
        employee_id: The unique employee ID, such as E1001.

    Returns:
        A dictionary containing employee details
        or an error message if the employee is not found.
    """

    employee = EMPLOYEES.get(employee_id)

    if employee:
        return {
            "status": "success",
            "employee": employee
        }

    return {
        "status": "error",
        "message": f"No employee found with ID {employee_id}"
    }
