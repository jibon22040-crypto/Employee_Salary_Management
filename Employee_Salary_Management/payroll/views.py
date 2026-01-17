from django.shortcuts import render,redirect
from .models import AuthUserModel,SalaryModel
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages

@login_required
def Home(req):
    return render(req,'home.html')

def Sign_Up(req):
    if req.method == "POST":
        Company_Name = req.POST.get('Company_Name')
        User_Name = req.POST.get('User_Name')
        Email = req.POST.get('Email')
        Password = req.POST.get('Password')
        Confirm_Password = req.POST.get('Confirm_Password')
        
        User_Exists = AuthUserModel.objects.filter(username = User_Name).exists()
        
        if User_Exists:
            messages.warning(req,"Already Exists User_Name")
            return redirect('Sign_In')
            
        if Password == Confirm_Password:
            AuthUserModel.objects.create_user(
                company_name = Company_Name,
                username = User_Name,
                email = Email,
                password = Password,
            )
            return redirect('Sign_In')
        else:
            messages.warning(req,"Password doesn't match")
            return redirect('Sign_Up')
    return render(req,'signup.html')

def Sign_In(req):
    if req.method =="POST":
        User_Name = req.POST.get('User_Name')
        Password = req.POST.get('Password')
        
        User = authenticate(req,username = User_Name,password = Password)
        
        if User:
            login(req,User)
            messages.success(req,"Successfully Login")
            return redirect('Home')
        else:
            messages.warning(req,"Invalid")
            return redirect('Sign_In')
    return render(req,'signin.html')

def Log_out(req):
    logout(req)
    return redirect('Sign_In')


def Add_Employee(req):
    if req.method == "POST":
        Employee_Name = req.POST.get('Employee_Name')
        Employee_Photo = req.FILES.get('Employee_Photo')
        Basic_Salary = float(req.POST.get('Basic_Salary'))
        hra = float(req.POST.get('HRA'))
        Bonus = float(req.POST.get('Bonus'))
        Tax_Percent = float(req.POST.get('Tax_Percent'))
        
        hra_p = (hra/100)*Basic_Salary
        gross_salary = Basic_Salary + hra_p + Bonus
        net_salary = gross_salary - (gross_salary * Tax_Percent / 100)
        
        SalaryModel.objects.create(
            Employee_Name = Employee_Name,
            Employee_Photo = Employee_Photo,
            Basic_Salary = Basic_Salary,
            hra = hra_p,
            Bonus = Bonus,
            Tax_Percent = Tax_Percent,
            Gross_salary = gross_salary,
            Net_salary = net_salary
        )
        return redirect('Employee_List')
    return render(req,'add_employee.html')

def Employee_List(req):
    Employee_Data = SalaryModel.objects.all()
    
    return render(req,'employeelist.html',{'employees':Employee_Data})

def Edit_List(req,id):
    Employees = SalaryModel.objects.get(id = id)
    
    
    if req.method == "POST":
        Employees.Employee_Name = req.POST.get('Employee_Name')
        if req.FILES.get('Employee_Photo'):
            Employees.Employee_Photo = req.FILES.get('Employee_Photo')
        Employees.Basic_Salary = float(req.POST.get('Basic_Salary'))
        Employees.hra = float(req.POST.get('HRA'))
        Employees.Bonus = float(req.POST.get('Bonus'))
        Employees.Tax_Percent = float(req.POST.get('Tax_Percent'))
        Employees.save()
        
        return redirect('Employee_List')
    return render(req,'add_employee.html',{'employee':Employees})

def Delete(req,id):
    SalaryModel.objects.get(id = id).delete()
    
    return redirect('Employee_List')

def Employee_Details(req,id):
    Employee_L = SalaryModel.objects.get(id=id)
    
    return render(req,'employee_details.html',{'Employee_list':Employee_L})