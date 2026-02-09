from django.shortcuts import render,redirect
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.hashers import check_password
from django.contrib.auth import update_session_auth_hash
from django.contrib import messages
from .models import *


def Home(request):
    return render(request, 'master/home.html')


def Register(request):
    if request.method == 'POST':
        full_name = request.POST.get('full_name')
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')
        
        user_exists = CustomAuthUser.objects.filter(username=username).exists()
        
        if user_exists:
            messages.warning(request, 'User already exists.')
            return redirect('Register')
        
        if password == confirm_password:
            CustomAuthUser.objects.create_user(
                full_name=full_name,
                username=username,
                password=password,
                email=email,
                user_types = 'Admin',
            )
            messages.success(request, 'Account Successfully created.')
            return redirect('Log_In')
        else:
            messages.warning(request, 'Both password not matched.')
            return redirect('Register')
    
    return render(request, 'auth/register.html')


def Log_In(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            messages.success(request, 'Welcome To your Dashboard.')
            return redirect('Home')
        else:
            messages.warning(request, 'Invalid credentials.')
            return redirect('Log_In')
    
    
    return render(request, 'auth/login.html')


def Log_Out(request):
    logout(request)
    messages.success(request, 'Log Out Sucessful!')
    return redirect("Log_In")


def Change_Password(request):
    c_user = request.user
    if request.method == 'POST':
        old_password = request.POST.get('old_password')
        new_password = request.POST.get('new_password')
        confirm_new_password = request.POST.get('confirm_new_password')

        if new_password == confirm_new_password:
            if check_password(old_password,c_user.password):
                c_user.set_password(new_password) 
                c_user.save()
                update_session_auth_hash(request, c_user)
                messages.success(request, 'Password successfully changed.')
                return redirect('Home')

    return render(request, 'auth/change_pass.html')