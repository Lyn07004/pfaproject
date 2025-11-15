from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth import logout
from django.db import models
from .models import Profile, Invoice, EmailMessage

from .models import Profile
from .forms import ClientForm

from accounts.models import CustomUser

# -------------------------
# CLIENT MANAGEMENT
# -------------------------

# List all clients
@login_required
def client_list(request):
    users = Profile.objects.all()
    return render(request, "cl_mg/client_list.html", {'users': users})

# Add a new client
@login_required
def add_client(request):
    if request.method == "POST":
        form = ClientForm(request.POST)
        if form.is_valid():

            
            new_user = CustomUser.objects.create_user(
                username=form.cleaned_data['email'],   # or a generated username
                email=form.cleaned_data['email'],
                password="client123",  # You can later send them a real password
                role="client"
            )

            # Create the Profile linked to that new user
            client_profile = form.save(commit=False)
            client_profile.user = new_user
            client_profile.is_complete = True   # Admin-created clients are complete
            client_profile.save()

            messages.success(request, "Client added successfully!")
            return redirect('client_list')

        else:
            messages.error(request, "Please correct the errors below.")
    else:
        form = ClientForm()

    return render(request, "cl_mg/add_client.html", {'form': form})

# Edit an existing client
@login_required
def edit_client(request, id):
    user = get_object_or_404(Profile, pk=id)
    if request.method == "POST":
        form = ClientForm(request.POST, instance=user)
        if form.is_valid():
            profile = form.save(commit=False)
            profile.is_complete = True  # mark as complete when admin edits
            profile.save()
            messages.success(request, "Client updated successfully!")
            return redirect('client_list')
        else:
            messages.error(request, "Please correct the errors below.")
    else:
        form = ClientForm(instance=user)
    return render(request, "cl_mg/edit_client.html", {'form': form, 'user': user})

# Delete a client
@login_required
def delete_client(request, id):
    user = get_object_or_404(Profile, pk=id)
    if request.method == "POST":
        user.delete()
        messages.success(request, "Client deleted successfully!")
    return redirect('client_list')


# -------------------------
# ADMIN DASHBOARD
# -------------------------

@login_required
def admin_dashboard(request):
    total_clients = Profile.objects.count()
    latest_clients = Profile.objects.order_by('-id')[:5]
    incomplete_clients = Profile.objects.filter(is_complete=False)  # new

    context = {
        'total_clients': total_clients,
        'latest_clients': latest_clients,
        'incomplete_clients': incomplete_clients,
    }
    return render(request, "cl_mg/admin_dashboard.html", context)


# -------------------------
# CLIENT DASHBOARD
# -------------------------

@login_required
def client_dashboard(request):
    profile = request.user.profile  # OneToOneField from User -> Profile
    invoices = profile.invoices.all()  # use related_name from Invoice model

    if request.method == "POST":
        subject = request.POST.get('subject')
        message_text = request.POST.get('message')
        if subject and message_text:
            # Save the email
            EmailMessage.objects.create(
                client=profile,
                subject=subject,
                message=message_text
            )
            messages.success(request, "Your message has been sent to the admin!")
            return redirect('client_dashboard')

    context = {
        'profile': profile,
        'invoices': invoices
    }
    return render(request, "cl_mg/client_dashboard.html", context)

# -------------------------
# EMAILS
# -------------------------

@login_required
def email_list(request):
    query = request.GET.get('q', '')
    emails = EmailMessage.objects.all().order_by('-date_sent')

    if query:
        emails = emails.filter(
            models.Q(subject__icontains=query) |
            models.Q(client__full_name__icontains=query)
        )

    context = {
        "emails": emails,
        "query": query
    }
    return render(request, "cl_mg/email_list.html", context)

@login_required
def email_detail(request, pk):
    email = get_object_or_404(EmailMessage, pk=pk)
    return render(request, "cl_mg/email_detail.html", {"email": email})

# -------------------------
# INVOICES
# -------------------------

@login_required
def client_invoices(request):
    profile = request.user.profile  # get the logged-in client's profile
    invoices = profile.invoices.all()  # only this client's invoices
    return render(request, "cl_mg/invoice_client.html", {"invoices": invoices})

@login_required
def admin_invoices(request):
    invoices = Invoice.objects.all().order_by('-date_issued')
    return render(request, "cl_mg/invoice_list.html", {"invoices": invoices})

# -------------------------
# LOGOUT
# -------------------------

@login_required
def logout_view(request):
    logout(request)
    return redirect('login')
