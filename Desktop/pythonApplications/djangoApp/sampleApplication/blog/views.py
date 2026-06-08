from django.shortcuts import render, redirect
from django.contrib import messages
from django.http import HttpResponse
from .models import Department, Role, Employee
from .service import BlogServices

# Create your views here.
def index(request):
    if request.method == "POST":
        BlogServices.createEmployeeRecord(
            firstName = request.POST.get('first_name'),
            lastName = request.POST.get('last_name'),
            email = request.POST.get('email_address'),
            phone = request.POST.get('phone_number'),
            physical = request.POST.get('physical_address'),
            postal = request.POST.get('postal_address'),
            departmentId = request.POST.get('department'),
            roleId = request.POST.get('role'),
            hireDate = request.POST.get('hire_date'),
            createdBy = request.user
        )
        
        return redirect('index')
    
    employees = BlogServices.getAllEmployees()
    departments = BlogServices.getDepartmentList()
    roles = BlogServices.getRoleList()

    return render(request, 'blog/index.html', {'employees': employees, 'departments': departments, 'roles': roles})

def about(request):
    return render(request, 'blog/about.html')