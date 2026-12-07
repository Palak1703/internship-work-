 
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

# Temporary database

users = {
    "admin": {"password": "123", "role": "admin"},
    "palak": {"password": "123", "role": "employee"}
}

employees = {}

logged_in_users = {}


# Employee model

class Employee(BaseModel):
    name: str
    department: str
    salary: int


# Register

@app.post("/register", status_code=201)
def register(username: str, password: str):

    if username in users:
        raise HTTPException(status_code=400, detail="User already exists")

    users[username] = {
        "password": password,
        "role": "employee"
    }

    return {"message": "Registration successful"}


# Login (Authentication)

@app.post("/login")
def login(username: str, password: str):

    if username not in users or users[username]["password"] != password:
        raise HTTPException(status_code=401, detail="Invalid login")

    logged_in_users[username] = True

    return {"message": "Login successful"}


# Authorization function

def check_admin(username: str):

    if username not in logged_in_users:
        raise HTTPException(status_code=401, detail="Please login first")

    if users[username]["role"] != "admin":
        raise HTTPException(status_code=403, detail="Access denied")


# Create Employee (POST)

@app.post("/employees", status_code=201)
def create_employee(username: str, employee: Employee):

    check_admin(username)

    emp_id = len(employees) + 1

    employees[emp_id] = employee.dict()

    return {"message": "Employee created", "id": emp_id}


# Get All Employees (GET)

@app.get("/employees")
def get_employees(username: str):

    if username not in logged_in_users:
        raise HTTPException(status_code=401, detail="Please login first")

    return employees


# Get Employee By ID (PATH)

@app.get("/employees/{emp_id}")
def get_employee(emp_id: int, username: str):

    if username not in logged_in_users:
        raise HTTPException(status_code=401, detail="Please login first")

    if emp_id not in employees:
        raise HTTPException(status_code=404, detail="Employee not found")

    return employees[emp_id]


# Update Employee (PUT)

@app.put("/employees/{emp_id}")
def update_employee(emp_id: int, username: str, employee: Employee):

    check_admin(username)

    if emp_id not in employees:
        raise HTTPException(status_code=404, detail="Employee not found")

    employees[emp_id] = employee.dict()

    return {"message": "Employee updated"}


# Delete Employee (DELETE)

@app.delete("/employees/{emp_id}")
def delete_employee(emp_id: int, username: str):

    check_admin(username)

    if emp_id not in employees:
        raise HTTPException(status_code=404, detail="Employee not found")

    del employees[emp_id]

    return {"message": "Employee deleted"}

