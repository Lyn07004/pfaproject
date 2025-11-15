# cl_mg/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('', views.admin_dashboard, name='admin_dashboard'), 
    path('clients/', views.client_list, name='client_list'),
    path('add/', views.add_client, name='add_client'),
    path('edit/<int:id>/', views.edit_client, name='edit_client'),
    path('delete/<int:id>/', views.delete_client, name='delete_client'),
    path('emails/', views.email_list, name='email_list'),
    path('emails/<int:pk>/', views.email_detail, name='email_detail'),

   # urls.py
    path('invoices/client/', views.client_invoices, name='invoice_client'),
    path('invoices/admin/', views.admin_invoices, name='invoice_list'),
    path('dashboard/', views.client_dashboard, name='client_dashboard'),
    path('logout/', views.logout_view, name='logout'),

]
