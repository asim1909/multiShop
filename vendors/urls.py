from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.register_vendor, name='register_vendor'),
    path('dashboard/', views.vendor_dashboard, name='vendor_dashboard'),
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('approve/<int:pk>/', views.approve_vendor, name='approve_vendor'),
    path('delete/<int:pk>/', views.delete_vendor, name='delete_vendor'),
]
