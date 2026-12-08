from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from django.shortcuts import redirect, render


def register_page(request):
    if request.user.is_authenticated:
        return redirect("home_page")
    if request.method == "POST":
        username = request.POST.get("student_name", "").strip()
        email = request.POST.get("student_email", "").strip().lower()
        first_name = request.POST.get("first_name", "").strip()
        last_name = request.POST.get("last_name", "").strip()
        password = request.POST.get("password", "")
        confirm_password = request.POST.get("confirm_password", "")

        if not all([username, email, password, confirm_password]):
            messages.error(request, "Please fill in all required fields.")
        elif password != confirm_password:
            messages.error(request, "Password and confirm password do not match.")
        elif User.objects.filter(username=username).exists():
            messages.error(request, "This username is already taken.")
        elif User.objects.filter(email=email).exists():
            messages.error(request, "An account with this email already exists.")
        else:
            try:
                validate_password(password)
                User.objects.create_user(
                    username=username, email=email, password=password,
                    first_name=first_name, last_name=last_name,
                )
            except ValidationError as error:
                for message in error.messages:
                    messages.error(request, message)
            else:
                messages.success(request, "Account created successfully. Please log in.")
                return redirect("login_page")
    return render(request, "register.html")


def login_page(request):
    if request.user.is_authenticated:
        return redirect("home_page")
    if request.method == "POST":
        username = request.POST.get("student_name", "").strip()
        password = request.POST.get("password", "")
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, f"Welcome, {user.first_name or user.username}!")
            return redirect("home_page")
        messages.error(request, "Invalid username or password.")
    return render(request, "login.html")


@login_required(login_url="login_page")
def home_page(request):
    return render(request, "home.html")


@login_required(login_url="login_page")
def logout_view(request):
    if request.method == "POST":
        logout(request)
        messages.success(request, "You have been logged out.")
        return redirect("login_page")
    return redirect("home_page")
