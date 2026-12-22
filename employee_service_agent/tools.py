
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

from google.adk.tools import ToolContext

def get_employee_details(employee_id: str, tool_context: ToolContext ) -> dict:
    """
    Retrieve employee details using the employee ID.

    Args:
        employee_id: The unique employee ID, such as E1001.

    Returns:
        Employee details or an error message.
    """

    employee = EMPLOYEES.get(employee_id)

    if employee:
        tool_context.state["current_employee_id"] = employee_id
        tool_context.state["current_employee_name"] = employee["name"]
        tool_context.state["current_employee_department"] = employee["department"]
        return {
            "status": "success",
            "employee": employee,
             "message": "Employee details retrieved successfully."
        }
    return {
        "status": "error",
        "message": f"No employee found with ID {employee_id}"
    }

# Sample department records
DEPARTMENTS = {
    "Data Engineering": {
        "department": "Data Engineering",
        "manager": "Anil Mehta",
        "location": "Bangalore",
        "employee_count": 25
    },
    "Human Resources": {
        "department": "Human Resources",
        "manager": "Neha Kapoor",
        "location": "Delhi",
        "employee_count": 12
    },
    "Finance": {
        "department": "Finance",
        "manager": "Rajesh Gupta",
        "location": "Mumbai",
        "employee_count": 18
    }
}


def get_department_details(department_name: str) -> dict:
    """
    Retrieve department information using the department name.

    Args:
        department_name: Name of the department.

    Returns:
        Department information or an error message.
    """
    department = DEPARTMENTS.get(department_name)

    if department:
        return {
            "status": "success",
            "department": department
        }

    return {
        "status": "error",
        "message": f"Department '{department_name}' not found."
    }


# Sample employee leave balances
LEAVE_BALANCES = {
    "E1001": {
        "employee_id": "E1001",
        "annual_leave": 12,
        "sick_leave": 5,
        "casual_leave": 3
    },
    "E1002": {
        "employee_id": "E1002",
        "annual_leave": 15,
        "sick_leave": 6,
        "casual_leave": 4
    },
    "E1003": {
        "employee_id": "E1003",
        "annual_leave": 8,
        "sick_leave": 4,
        "casual_leave": 2
    }
}


def get_leave_balance(employee_id: str) -> dict:
    """
    Retrieve the available leave balance for an employee.

    Args:
        employee_id: Unique employee ID, such as E1001.

    Returns:
        Leave balance information or an error message.
    """
    leave_balance = LEAVE_BALANCES.get(employee_id)

    if leave_balance:
        return {
            "status": "success",
            "leave_balance": leave_balance
        }

    return {
        "status": "error",
        "message": f"Leave balance not found for employee {employee_id}."
    }

def get_saved_employee_leave_balance( tool_context: ToolContext) ->dict:
        """
    Retrieve the leave balance for the employee
    previously selected in the current conversation.

    Returns:
        Employee leave balance or an error message
        if no employee has been selected.
    """
        employee_id = tool_context.state.get("current_employee_id")
    
        leave_balance = LEAVE_BALANCES.get(employee_id)
            
        if leave_balance:
            return {
                "status": "success",
                "employee_id": employee_id,
                "employee_name": tool_context.state.get(
                    "current_employee_name"
                ),
                "leave_balance": leave_balance
            }

        return {
            "status": "error",
            "message": f"Leave balance not found for employee {employee_id}."
        }
    