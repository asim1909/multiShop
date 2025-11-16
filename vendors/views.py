from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Vendor
from .forms import VendorRegistrationForm
from products.models import Product
from orders.models import Order

@login_required
def register_vendor(request):
    # Check if user already has a vendor account
    if hasattr(request.user, 'vendor'):
        messages.info(request, 'You already have a vendor account.')
        return redirect('vendor_dashboard')
    
    if request.method == 'POST':
        form = VendorRegistrationForm(request.POST)
        if form.is_valid():
            vendor = form.save(commit=False)
            vendor.user = request.user
            vendor.save()
            messages.success(request, 'Vendor registration submitted! Waiting for admin approval.')
            return redirect('vendor_dashboard')
    else:
        form = VendorRegistrationForm()
    return render(request, 'vendors/register.html', {'form': form})

@login_required
def vendor_dashboard(request):
    try:
        vendor = request.user.vendor
        products = Product.objects.filter(vendor=vendor)
        return render(request, 'vendors/dashboard.html', {
            'vendor': vendor,
            'products': products
        })
    except Vendor.DoesNotExist:
        messages.warning(request, 'Please register as a vendor first.')
        return redirect('register_vendor')

@login_required
def admin_dashboard(request):
    # Check if user is superuser
    if not request.user.is_superuser:
        messages.error(request, 'Access denied. Superuser only.')
        return redirect('home')
    
    vendors = Vendor.objects.all().order_by('-created_at')
    products = Product.objects.all().order_by('-created_at')[:10]
    orders = Order.objects.all().order_by('-created_at')[:10]
    
    stats = {
        'total_vendors': Vendor.objects.count(),
        'approved_vendors': Vendor.objects.filter(is_approved=True).count(),
        'pending_vendors': Vendor.objects.filter(is_approved=False).count(),
        'total_products': Product.objects.count(),
        'total_orders': Order.objects.count(),
    }
    
    return render(request, 'vendors/admin_dashboard.html', {
        'vendors': vendors,
        'products': products,
        'orders': orders,
        'stats': stats
    })

@login_required
def approve_vendor(request, pk):
    if not request.user.is_superuser:
        messages.error(request, 'Access denied.')
        return redirect('home')
    
    vendor = get_object_or_404(Vendor, pk=pk)
    vendor.is_approved = True
    vendor.save()
    messages.success(request, f'{vendor.shop_name} has been approved!')
    return redirect('admin_dashboard')

@login_required
def delete_vendor(request, pk):
    if not request.user.is_superuser:
        messages.error(request, 'Access denied.')
        return redirect('home')
    
    vendor = get_object_or_404(Vendor, pk=pk)
    shop_name = vendor.shop_name
    vendor.delete()
    messages.success(request, f'{shop_name} has been deleted!')
    return redirect('admin_dashboard')
