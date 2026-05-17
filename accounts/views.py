from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from django.contrib.auth import login,logout,authenticate

def register(request):
    if request.method=='POST':
        username=request.POST['username']
        password=request.POST['password']
        password2=request.POST['password2']

        if password!=password2:
            return render(request,'accounts/register.html',{"error":'passwords are not match'})
        
        if User.objects.filter(username=username).exists():
            return render(request,'accounts/register.html',{"error":'This username is already taken'})
        user=User.objects.create_user(username=username,password=password)
        login(request,user)
        return redirect('books')
    else:
        return render(request,'accounts/register.html')            
    
def login_user(request):
    if request.method=='POST':
        username=request.POST['username']
        password=request.POST['password']

        user=authenticate(
            request,
            username=username,
            password=password)

        if not user:
            return render(request,'accounts/login.html',{"error":'username or password is not correct'})
        login(request,user)
        return redirect('books')
    else:
        return render(request,'accounts/login.html')
    
def logout_user(request):
    logout(request)
    return redirect('login')
