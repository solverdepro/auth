from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import AuthenticationForm
from .forms import RegisterForm
from django.contrib import messages
from django.contrib.auth.decorators import login_required #require a user to login first before opening dashboard

#register view, which create user account by saving data to the database
def register_view(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        user = form.save(commit=False)     
        user.set_password(form.cleaned_data['password']) #hashing a password
        user.save()  #save data to the database or model
        messages.success(request,"Account created successfully, Now you can login")
        return redirect("login")
    else:
        form = RegisterForm
    return render(request,"account/register.html",{"form":form})

#login view
def login_view(request):
    if request.method == "POST":
        form = AuthenticationForm(data = request.POST) #gives login fields
        if form.is_valid():
            user = form.get_user() #retrieve the authenticated user
            login(request,user)
            messages.success(request,"congratulatin, you are now logged in!")
            return redirect('dashboard')
    else:
        form = AuthenticationForm()
    return render(request, "account/login.html", {"form":form})    

#logout view
def logout_view(request):
    logout(request)
    messages.success(request,"you have logged out successfully")
    return redirect("login")

#dashboard view
@login_required
def dashboard_view(request):
    return render(request,"account/dashboard.html")

