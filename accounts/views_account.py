from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.shortcuts import render, redirect

# ✅ Signup
def signup_view(request):
    if request.method == "POST":
        username = request.POST['username']
        email = request.POST['email']
        password1 = request.POST['password1']
        password2 = request.POST['password2']

        if password1 != password2:
            messages.error(request, "Passwords do not match!")
            return redirect('signup')

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already taken!")
            return redirect('signup')

        user = User.objects.create_user(username=username, email=email, password=password1)
        user.save()
        messages.success(request, "Account created successfully! You can log in now.")
        return redirect('login')

    return render(request, 'signup.html')


# ✅ Login
def login_view(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            messages.success(request, "Login successful!")
            return redirect('home')  # change 'home' to your dashboard view
        else:
            messages.error(request, "Invalid username or password")
            return redirect('login')

    return render(request, 'login.html')


# ✅ Logout
def logout_view(request):
    logout(request)
    messages.success(request, "You have been logged out")
    return redirect('login')


# ✅ Update User
def update_user(request):
    if request.user.is_authenticated:
        user = request.user
        if request.method == "POST":
            new_email = request.POST.get("email")
            if new_email:
                user.email = new_email
            user.save()
            messages.success(request, "Profile updated successfully!")
            return redirect('home')
        return render(request, "update.html", {"user": user})
    else:
        messages.error(request, "You must be logged in to update your profile.")
        return redirect('login')


# ✅ Delete User
def delete_user(request):
    if request.user.is_authenticated:
        user = request.user
        user.delete()
        messages.success(request, "Account deleted successfully!")
        return redirect('signup')
    else:
        messages.error(request, "You must be logged in to delete your account.")
        return redirect('login')
