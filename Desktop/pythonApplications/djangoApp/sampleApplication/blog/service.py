from .models import Department, Role, Employee
from django.db import transaction


class BlogServices:
    @staticmethod
    def getAllEmployees():
        return Employee.objects.all()
            
    @staticmethod
    def getEmployeeRecord(employeeId):
        record = Employee.objects.filter(id == employeeId).first()
        return record
    
    @staticmethod
    def getDepartmentList():
        return Department.objects.all()
    
    @staticmethod
    def getRoleList():
        return Role.objects.all()
    
    @staticmethod
    def generateEmployeeRef():
        # generate employee reference EMP-0001
        last_employee = Employee.objects.order_by('-employee_id').first()
        if last_employee and last_employee.employee_id.startswith("EMP-"):
            last_number = int(last_employee.employee_id.split("-")[1])
            new_number = last_number + 1
        else:
            new_number = 1
        
        return f"EMP-{new_number:04d}"
    
    @staticmethod
    @transaction.atomic
    def createEmployeeRecord(firstName, lastName, email, phone, physical, postal, departmentId, roleId, hireDate, createdBy):
        department = Department.objects.filter(id=departmentId).first()
        role = Role.objects.filter(id=roleId).first()

        emplyee_email = Employee.objects.filter(email_address= email).exists()
        if emplyee_email:
            raise ValueError("employee email address already registered")
        
        employee_phone = Employee.objects.filter(phone_number=phone).exists()
        if employee_phone:
            raise ValueError("employee phone number already registered!")
        
        employee = Employee.objects.create(
            employee_id = BlogServices.generateEmployeeRef(),
            first_name = firstName,
            last_name = lastName,
            email_address = email,
            phone_number = phone,
            physical_address = physical,
            postal_address = postal,
            department = department,
            role = role,
            hire_date = hireDate,
            created_by = createdBy
        )
        return employee
