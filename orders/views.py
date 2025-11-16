from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Order, OrderItem
from products.models import Product

@login_required
def cart(request):
    cart_items = request.session.get('cart', {})
    products = []
    total = 0
    
    for product_id, quantity in cart_items.items():
        try:
            product = Product.objects.get(pk=product_id)
            subtotal = product.price * quantity
            total += subtotal
            products.append({
                'product': product,
                'quantity': quantity,
                'subtotal': subtotal
            })
        except Product.DoesNotExist:
            pass
    
    return render(request, 'orders/cart.html', {
        'products': products,
        'total': total
    })

@login_required
def add_to_cart(request, pk):
    product = get_object_or_404(Product, pk=pk)
    cart = request.session.get('cart', {})
    
    product_id = str(pk)
    if product_id in cart:
        cart[product_id] += 1
    else:
        cart[product_id] = 1
    
    request.session['cart'] = cart
    messages.success(request, f'{product.name} added to cart!')
    return redirect('product_list')

@login_required
def remove_from_cart(request, pk):
    cart = request.session.get('cart', {})
    product_id = str(pk)
    
    if product_id in cart:
        del cart[product_id]
        request.session['cart'] = cart
        messages.success(request, 'Item removed from cart!')
    
    return redirect('cart')

@login_required
def checkout(request):
    cart_items = request.session.get('cart', {})
    
    if not cart_items:
        messages.warning(request, 'Your cart is empty!')
        return redirect('cart')
    
    if request.method == 'POST':
        shipping_address = request.POST.get('shipping_address')
        
        # Calculate total
        total = 0
        order_items = []
        
        for product_id, quantity in cart_items.items():
            try:
                product = Product.objects.get(pk=product_id)
                if product.stock >= quantity:
                    total += product.price * quantity
                    order_items.append({
                        'product': product,
                        'quantity': quantity,
                        'price': product.price
                    })
                else:
                    messages.error(request, f'Not enough stock for {product.name}')
                    return redirect('cart')
            except Product.DoesNotExist:
                pass
        
        # Create order
        order = Order.objects.create(
            user=request.user,
            total_amount=total,
            shipping_address=shipping_address
        )
        
        # Create order items and update stock
        for item in order_items:
            OrderItem.objects.create(
                order=order,
                product=item['product'],
                quantity=item['quantity'],
                price=item['price']
            )
            item['product'].stock -= item['quantity']
            item['product'].save()
        
        # Clear cart
        request.session['cart'] = {}
        messages.success(request, 'Order placed successfully!')
        return redirect('order_detail', pk=order.pk)
    
    # Calculate cart total for display
    total = 0
    for product_id, quantity in cart_items.items():
        try:
            product = Product.objects.get(pk=product_id)
            total += product.price * quantity
        except Product.DoesNotExist:
            pass
    
    return render(request, 'orders/checkout.html', {'total': total})

@login_required
def order_list(request):
    orders = Order.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'orders/list.html', {'orders': orders})

@login_required
def order_detail(request, pk):
    order = get_object_or_404(Order, pk=pk, user=request.user)
    return render(request, 'orders/detail.html', {'order': order})
