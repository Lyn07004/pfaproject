from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required

from .models import CustomUser
from cl_mg.models import Profile


# -------------------------------
#  REGISTER (Only for clients)
# -------------------------------
def register_view(request):
    if request.method == "POST":

        # We REMOVE the "role" from POST to avoid accidental admin creation
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")
        first_name = request.POST.get("first_name")
        last_name = request.POST.get("last_name")

        # Username must be unique
        if CustomUser.objects.filter(username=username).exists():
            messages.error(request, "Username already exists.")
            return redirect("register")

        # Create a CLIENT user (NOT admin)
        user = CustomUser.objects.create_user(
            username=username,
            email=email,
            password=password,
            first_name=first_name,
            last_name=last_name,
            role="client"   # FORCE role to "client"
        )

        # Create the profile for that client
        Profile.objects.create(
            user=user,
            full_name=f"{first_name} {last_name}",
            email=email,
            is_complete=False   # Admin must approve or complete
        )

        messages.success(request, "Account created successfully! Please wait for admin approval.")
        return redirect("login")

    return render(request, "accounts/register.html")



# -------------------------------
#  LOGIN
# -------------------------------
def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect("redirect_dashboard")
        else:
            messages.error(request, "Invalid username or password.")
            return redirect("login")

    return render(request, "accounts/login.html")



# -------------------------------
#  DASHBOARD REDIRECTOR
# -------------------------------
@login_required
def redirect_dashboard(request):

    # If admin → go to admin dashboard
    if request.user.role == "admin":
        return redirect("admin_dashboard")

    # For client → check profile
    try:
        profile = request.user.profile
    except Profile.DoesNotExist:
        messages.error(request, "Your profile is missing. Contact admin.")
        return redirect("logout")

    # Prevent clients without approval
    if not profile.is_complete:
        messages.warning(request, "Your account is awaiting approval.")
        return redirect("logout")

    return redirect("client_dashboard")



# -------------------------------
#  LOGOUT
# -------------------------------
def logout_view(request):
    logout(request)
    return redirect("login")
