
from django.contrib import admin
from django.conf import settings
from django.conf.urls.static import static
from django.urls import path
from payroll.views import *

urlpatterns = [
    path('admin/', admin.site.urls),
    path('Home/',Home,name='Home'),
    path('',Sign_Up,name='Sign_Up'),
    path('Sign_In/',Sign_In,name='Sign_In'),
    path('Log_out/',Log_out,name='Log_out'),
    
    path('Add_Employee/',Add_Employee,name='Add_Employee'),
    path('Employee_List/',Employee_List,name='Employee_List'),
    path('Edit_List/<int:id>/',Edit_List,name='Edit_List'),
    path('Delete/<int:id>/',Delete,name='Delete'),
    
    path('Employee_Details/<int:id>/',Employee_Details,name='Employee_Details'),
]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
