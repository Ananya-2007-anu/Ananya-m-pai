from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User


from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
reports = []
def login_view(request):
    if request.method == 'POST':
        # Instead of authenticating, go to register page
        return redirect('register')
    
    
    return render(request, 'disaster/login.html')


def report(request):
    return render(request, 'disaster/report.html')

def register_view(request):
    return render(request, 'disaster/register.html')


# REGISTEfrom django.contrib.auth.models import User

from django.contrib.auth.models import User

from django.shortcuts import render, redirect
from django.contrib.auth.models import User

def register_view(request):
    if request.method == 'POST':
        fullname = request.POST.get('fullname')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm = request.POST.get('confirm')

        if password != confirm:
            return render(request, 'disaster/register.html', {
                'error': 'Passwords do not match'
            })

        User.objects.create_user(username=email, email=email, password=password)

        return redirect('home')

    # ✅ VERY IMPORTANT (handles GET request)
    return render(request, 'disaster/register.html')

from django.shortcuts import render, redirect
from django.contrib.auth.models import User

from django.contrib.auth.models import User

def register(request):
    if request.method == 'POST':
        fullname = request.POST.get('fullname')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm = request.POST.get('confirm')

        if password != confirm:
            return render(request, 'disaster/register.html', {
                'error': 'Passwords do not match'
            })

        # ✅ CHECK if user already exists
        if User.objects.filter(username=email).exists():
            return render(request, 'disaster/register.html', {
                'error': 'User already exists! Please login.'
            })

        # ✅ Create new user
        User.objects.create_user(username=email, email=email, password=password)

        return redirect('home')

    return render(request, 'disaster/register.html')

# HOME
def home(request):
    return render(request, 'disaster/home.html')


def report(request):
    if request.method == 'POST':
        data = request.POST.get('report')
        reports.append(data)
        return redirect('success')

    return render(request, 'disaster/report.html')


    return render(request, 'disaster/login.html')
def view_reports(request):
    return render(request, 'disaster/view_reports.html', {'reports': reports})
def success_view(request):
    return render(request, 'disaster/success.html')
def logout_user(request):
    logout(request)
    return redirect('login')