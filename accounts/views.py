from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import messages
from .forms import SignUpForm
from vendors.models import Vendor

def signup(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            
            # If user wants to be a vendor, create vendor profile
            if form.cleaned_data.get('is_vendor'):
                Vendor.objects.create(
                    user=user,
                    shop_name=form.cleaned_data.get('shop_name'),
                    phone=form.cleaned_data.get('phone'),
                    address=form.cleaned_data.get('address'),
                    is_approved=False
                )
                messages.success(request, 'Account created! Your vendor registration is pending approval.')
            else:
                messages.success(request, 'Account created successfully!')
            
            login(request, user)
            return redirect('home')
    else:
        form = SignUpForm()
    return render(request, 'accounts/signup.html', {'form': form})

def user_login(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f'Welcome back, {username}!')
                return redirect('home')
    else:
        form = AuthenticationForm()
    return render(request, 'accounts/login.html', {'form': form})

def user_logout(request):
    logout(request)
    messages.info(request, 'You have been logged out.')
    return redirect('home')
