from django.db import models
from django.contrib.auth.models import AbstractUser

class AuthUserModel(AbstractUser):
    company_name = models.CharField(max_length=100,null=True)
    
    def __str__(self):
        return self.username
    
class SalaryModel(models.Model):
    Employee_Name = models.CharField(max_length=100,null=True)
    Employee_Photo = models.ImageField(upload_to="Picture",null=True)
    Basic_Salary = models.FloatField(null=True)
    hra = models.FloatField(null=True)
    Bonus = models.FloatField(null=True)
    Tax_Percent = models.FloatField(null=True)
    Gross_salary = models.FloatField(null=True)
    Net_salary = models.FloatField(null=True)
    
    def __str__(self):
        return self.Employee_Name
    
    