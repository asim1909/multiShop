from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Product
from .forms import ProductForm
from vendors.models import Vendor

def product_list(request):
    products = Product.objects.filter(is_active=True)
    
    # Filter by category if provided
    category = request.GET.get('category')
    if category:
        products = products.filter(category=category)
    
    # Search functionality
    search = request.GET.get('search')
    if search:
        products = products.filter(name__icontains=search)
    
    return render(request, 'products/list.html', {
        'products': products,
        'selected_category': category,
        'search_query': search
    })

def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    return render(request, 'products/detail.html', {'product': product})

@login_required   
def add_product(request):
    try:
        vendor = request.user.vendor
        if not vendor.is_approved:
            messages.warning(request, 'Your vendor account is pending approval.')
            return redirect('vendor_dashboard')
    except Vendor.DoesNotExist:
        messages.error(request, 'You must be a vendor to add products.')
        return redirect('register_vendor')
    
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            product = form.save(commit=False)
            product.vendor = vendor
            product.save()
            messages.success(request, 'Product added successfully!')
            return redirect('vendor_dashboard')
    else:
        form = ProductForm()
    return render(request, 'products/add.html', {'form': form})

@login_required   
def edit_product(request, pk):
    product = get_object_or_404(Product, pk=pk)
    
    # Ensure the user owns this product
    if product.vendor.user != request.user:
        messages.error(request, 'You do not have permission to edit this product.')
        return redirect('vendor_dashboard')
    
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES, instance=product)
        if form.is_valid():
            form.save()
            messages.success(request, 'Product updated successfully!')
            return redirect('vendor_dashboard')
    else:
        form = ProductForm(instance=product)
    return render(request, 'products/edit.html', {'form': form, 'product': product})

@login_required
def delete_product(request, pk):
    product = get_object_or_404(Product, pk=pk)
    
    # Ensure the user owns this product
    if product.vendor.user != request.user:
        messages.error(request, 'You do not have permission to delete this product.')
        return redirect('vendor_dashboard')
    
    if request.method == 'POST':
        product.delete()
        messages.success(request, 'Product deleted successfully!')
        return redirect('vendor_dashboard')
    
    return render(request, 'products/delete.html', {'product': product})
