from django.contrib import admin
from .models import AuthUserModel,SalaryModel

admin.site.register([AuthUserModel,SalaryModel])