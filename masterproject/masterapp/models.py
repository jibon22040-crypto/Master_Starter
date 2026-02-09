from django.db import models
from django.contrib.auth.models import AbstractUser

class CustomAuthUser(AbstractUser):
    USER_TYPES=[
        ('Admin','Admin'),
        ('User','User'),
    ]
    full_name = models.CharField(max_length=100,null=True)
    user_types = models.CharField(choices=USER_TYPES,max_length=100,null=True)
    
    def __str__(self):
        return self.username
