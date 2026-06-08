from django.db import models
from django.utils import timezone
from django.contrib.auth.models import User

# Create your models here.
class Department(models.Model):
    name = models.CharField(max_length=150, unique=True)
    location = models.CharField(max_length=100, blank=True)

    def __str__(self):
        return self.name
    
class Role(models.Model):
    title = models.CharField(max_length=150, unique=True)
    base_salary = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)

    def __str__(self):
        return self.title

class Employee(models.Model):
    employee_id = models.CharField(max_length=20, unique=True)
    first_name = models.CharField(max_length=150)
    last_name = models.CharField(max_length=150)
    email_address = models.CharField(max_length=255, unique=True)
    phone_number = models.CharField(max_length=15, unique=True)
    physical_address = models.CharField(max_length=255)
    postal_address = models.CharField(max_length=255)
    department = models.ForeignKey(Department, on_delete=models.SET_NULL, null=True)
    role = models.ForeignKey(Role, on_delete=models.SET_NULL, null=True)
    hire_date = models.DateField()
    is_active = models.BooleanField(default=True)
    created_on = models.DateTimeField(default=timezone.now)
    created_by = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.employee_id} - {self.email_address} {self.phone_number}"

