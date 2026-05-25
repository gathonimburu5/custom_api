from fastapi import APIRouter
from pydantic import BaseModel
import json
import os

employee_router = APIRouter()

employee_file_path = "applications/data/employee.json"

class Employee(BaseModel):
    name: str
    position: str
    email: str

def load_employee_data():
    if os.path.exists(employee_file_path):
        with open(employee_file_path, "r") as file:
            return json.load(file)
    return []

def save_employee_data(data):
    with open(employee_file_path, "w") as file:
        json.dump(data, file, indent=4)

@employee_router.get("/employees")
async def get_employees():
    return load_employee_data()

@employee_router.get("/employees/{employee_id}")
async def get_employee(employee_id: int):
    employees = load_employee_data()
    for employee in employees:
        if employee["id"] == employee_id:
            return employee
    return {"error": "Employee not found"}

@employee_router.post("/employees")
async def create_employee(employee: Employee):
    sample_employee = load_employee_data()
    new_id = max(e["id"] for e in sample_employee) + 1
    employee_data = {"id": new_id, "name": employee.name, "position": employee.position, "email": employee.email}
    sample_employee.append(employee_data)
    save_employee_data(sample_employee)
    return employee_data

@employee_router.put("/employees/{employee_id}")
async def update_employee(employee_id: int, employee: Employee):
    sample_employee = load_employee_data()
    for e in sample_employee:
        if e["id"] == employee_id:
            e["name"] = employee.name
            e["position"] = employee.position
            e["email"] = employee.email
            save_employee_data(sample_employee)
            return e
    return {"error": "Employee not found"}

@employee_router.delete("/employees/{employee_id}")
async def delete_employee(employee_id: int):
    sample_employee = load_employee_data()
    for e in sample_employee:
        if e["id"] == employee_id:
            sample_employee.remove(e)
            save_employee_data(sample_employee)
            return {"message": "Employee deleted"}
    return {"error": "Employee not found"}