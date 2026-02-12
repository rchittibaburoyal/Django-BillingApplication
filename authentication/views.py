from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from .models import User


def LoginPage(request):

    if request.user.is_authenticated:

        return redirect('/inventory/products/')

    context = {
        "error": ""
    }

    if request.method == "POST":

        print(request.POST)

        user = authenticate(username = request.POST['username'], password = request.POST['password'])

        print(user.role)

        if user is not None:

            login(request, user)

            if user.role == 0:

                return redirect('/orders/all/customers/')
            
            elif user.role == 2:

                return redirect('/orders/orders/')
        
        else:

            context = {
                "error": "*Invalid username or password"
            }

            return render(request, 'login.html', context)

    return render(request, 'login.html', context)

def LogoutUser(request):

    logout(request)

    return redirect('/')

from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import get_user_model

User = get_user_model()


def SignupPage(request):

    if request.method == "POST":

        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        age = request.POST.get('age')
        role = request.POST.get('role')

        # Check if username exists
        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists!")
            return redirect('signup')

        # Create user
        new_user = User(
            username=username,
            email=email,
            age=age,
            role=role
        )

        new_user.set_password(password)  # 🔥 password hashing
        new_user.save()

        messages.success(request, "Account created successfully!")
        return redirect('login')

    return render(request, 'signup.html')






