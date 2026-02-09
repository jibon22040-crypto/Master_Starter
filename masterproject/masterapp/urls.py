
from django.contrib import admin
from django.urls import path
from .views import *

urlpatterns = [
    path('Home',Home,name='Home'),
    path('',Register,name='Register'),
    path('Log_In/',Log_In,name='Log_In'),
    path('Log_Out/',Log_Out,name='Log_Out'),
    path('Change_Password/',Change_Password,name='Change_Password'),
]
