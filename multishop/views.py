from django.shortcuts import render
from products.models import Product

def home(request):
    products = Product.objects.filter(is_active=True)[:8]
    return render(request, 'home.html', {'products': products})
