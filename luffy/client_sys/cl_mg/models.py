from django.db import models
from django.core.validators import RegexValidator, validate_email
from django.conf import settings

# Validators
cin_validator = RegexValidator(r'^\d{8}$', "CIN must be exactly 8 digits.")
phone_validator = RegexValidator(r'^\d{8}$', "Phone number must be exactly 8 digits.")
postal_code_validator = RegexValidator(r'^\d{4}$', "Postal code must be exactly 4 digits.")

class Governorate(models.Model):
    name = models.CharField(max_length=50, unique=True)
    def __str__(self):
        return self.name

class Delegation(models.Model):
    name = models.CharField(max_length=50)
    governorate = models.ForeignKey(Governorate, on_delete=models.CASCADE, related_name="delegations")
    def __str__(self):
        return f"{self.name} ({self.governorate.name})"

class Profile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="profile")
    full_name = models.CharField(max_length=100, blank=True)  # optional at first
    cin = models.CharField(max_length=8, unique=True, validators=[cin_validator], blank=True)
    client_code = models.CharField(max_length=50, unique=True, blank=True)
    first_name = models.CharField(max_length=100, blank=True)
    last_name = models.CharField(max_length=100, blank=True)
    email = models.EmailField(max_length=254, unique=True, validators=[validate_email])
    gsm = models.CharField(max_length=8, validators=[phone_validator], blank=True)
    telephone = models.CharField(max_length=8, validators=[phone_validator], null=True, blank=True)
    address = models.TextField(blank=True)
    governorate = models.ForeignKey(Governorate, on_delete=models.PROTECT, null=True, blank=True)
    delegation = models.ForeignKey(Delegation, on_delete=models.PROTECT, null=True, blank=True)
    postal_code = models.CharField(max_length=4, validators=[postal_code_validator], blank=True)
    is_complete = models.BooleanField(default=False)  # ✅ tracks admin completion

    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.client_code})"

class Invoice(models.Model):
    STATUS_CHOICES = [
        ('Paid', 'Paid'),
        ('Pending', 'Pending'),
        ('Overdue', 'Overdue'),
    ]
    
    client = models.ForeignKey(Profile, on_delete=models.CASCADE, related_name="invoices")
    invoice_number = models.CharField(max_length=20, unique=True)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    date_issued = models.DateField()
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='Pending')

    def __str__(self):
        return f"{self.invoice_number} - {self.client.full_name}"

class EmailMessage(models.Model):
    client = models.ForeignKey(Profile, on_delete=models.CASCADE, related_name="emails")
    subject = models.CharField(max_length=255)
    message = models.TextField()
    date_sent = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Email to {self.client.full_name} - {self.subject}"
