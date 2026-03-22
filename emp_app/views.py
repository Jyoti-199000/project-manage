from django.shortcuts import render,HttpResponse
from .models import Employee, department, role
from datetime import datetime

# Create your views here.
def index(request):
    return render(request, 'index.html')

def all_emp(request):
    """View to display all employees."""
    employees = Employee.objects.all()  # Retrieve all employees from the database
    context = {
        'employees': employees
    }
    # Logic to retrieve and display all employees
    return render(request, 'all_emp.html')  

def add_emp(request):
    if request.method=='post':
        name=request.post['name']
        salary=request.post['salary']
        bonus=request.post['bonus']
        phone=request.post['phone']
        dept=request.post['department']
        role=request.post['role']
        # hire_date=request.post['hire_date']
        new_emp= Employee(name=name,salary=salary,bonus=bonus,phone=phone,dept_id=dept,role_id=role)
        new_emp.save()
        return HttpResponse('emp added successfully')
    # Logic to add a new employee
    elif request.method=='get':
     return render(request, 'add_emp.html')
    else:
        return HttpResponse('an exception occured')

def remove_emp(request):
    # Logic to remove an employee
    return render(request, 'remove_emp.html')

def filter_emp(request):
    # Logic to filter employees based on criteria
    return render(request, 'filter_emp.html')