from django.conf import settings
from django.shortcuts import render, redirect, get_object_or_404
from members.models import Product
import razorpay
from .models import Cartlist, items
from django.core.exceptions import ObjectDoesNotExist
from django.shortcuts import get_object_or_404, redirect
from django.contrib import messages
from cart import views



# Generate cart session ID
def c_id(request):
    ct_id = request.session.session_key
    if not ct_id:
        request.session.create()
        ct_id = request.session.session_key
    return ct_id

# Cart Details View
def cart_details(request, tot=0, count=0, cart_items=None):
    try:
        ct = Cartlist.objects.get(cart_id=c_id(request))
        ct_items = items.objects.filter(cart=ct, active=True)
        for i in ct_items:
            tot += (float(i.prodt.price) * int(i.quan))
            count += int(i.quan)

    except ObjectDoesNotExist:
        ct_items = []
    return render(request, 'cart.html', {'ci': ct_items, 't': tot, 'cn': count})




from django.shortcuts import get_object_or_404, redirect
from django.contrib import messages
from .models import Product, Cartlist, items  # adjust names

def add_cart(request, product_id):
    # 1. Get the product
    prod = get_object_or_404(Product, id=product_id)

    # 2. Check if stock is available
    if prod.stock <= 0:
        messages.error(request, f"Sorry, {prod.name} is out of stock!")
        return redirect('cartDetails')

    # 3. Get or create the cart
    ct, created = Cartlist.objects.get_or_create(cart_id=c_id(request))

    # 3a. Store cart_id in session
    request.session['cart_id'] = ct.cart_id

    # 4. Get or create the cart item
    c_items, created = items.objects.get_or_create(prodt=prod, cart=ct)

    # 5. Increase quantity and reduce product stock
    if prod.stock > 0:
        c_items.quan += 1
        c_items.save()
        prod.stock -= 1
        prod.save()  # update stock
        messages.success(request, f"{prod.name} added to cart!")

    return redirect('cartDetails')


# (Optional) Placeholder views
def min_cart(request, product_id):
    # Get the cart
    cart_id = request.session.get('cart_id')
    if not cart_id:
        messages.error(request, "No active cart found!")
        return redirect('cartDetails')

    ct = get_object_or_404(Cartlist, cart_id=cart_id)

    # Get the product
    prod = get_object_or_404(Product, id=product_id)

    # Try to get the cart item
    try:
        c_items = items.objects.get(prodt=prod, cart=ct)

        # Decrement quantity
        if c_items.quan > 1:
            c_items.quan -= 1
            c_items.save()
            prod.stock += 1  # return stock
            prod.save()
        else:
            # If quantity is 1, remove the item completely
            c_items.delete()
            prod.stock += 1
            prod.save()

    except items.DoesNotExist:
        messages.error(request, "This item is not in your cart!")

    return redirect('cartDetails')

def cart_delete(request, product_id):
    ct = Cartlist.objects.get(cart_id=c_id(request))
    prod = get_object_or_404(Product, id=product_id)
    c_items = items.objects.get(prodt=prod, cart=ct)
    c_items.delete()
    return redirect('cartDetails')

from django.shortcuts import render
from .models import Cartlist, items

from django.shortcuts import render, redirect
from .models import Cartlist, items

from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Cartlist, items

from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Cartlist, items

def mock_payment_page(request):
    """
    Display the payment page using session cart (no login required)
    """
    cart_id = request.session.get('cart_id')
    cart = Cartlist.objects.filter(cart_id=cart_id).first() if cart_id else None
    cart_items = items.objects.filter(cart=cart) if cart else items.objects.none()

    total_items = sum([ci.quan for ci in cart_items])
    total_price = sum([ci.prodt.price * ci.quan for ci in cart_items])

    return render(request, 'mock_payment.html', {
        'ci': cart_items,
        'cn': total_items,
        't': total_price,
    })


def mock_process_payment(request):
    """
    Process anonymous payment safely without creating orders
    """
    if request.method != "POST":
        return redirect('mock_payment_page')

    # Safe parsing of payment info
    payment_method = request.POST.get('payment_method', '').strip()
    total_price = float(request.POST.get('total_price') or 0)
    paid_amount = float(request.POST.get('paid_amount') or 0)

    # Get session cart
    cart_id = request.session.get('cart_id')
    cart = Cartlist.objects.filter(cart_id=cart_id).first() if cart_id else None
    cart_items = items.objects.filter(cart=cart) if cart else items.objects.none()

    if not cart_items.exists():
        messages.error(request, "Your cart is empty!")
        return redirect('mock_payment_page')

    # Optional: Validate payment amount for UPI
    if payment_method.lower() == "upi" and paid_amount < total_price:
        return render(request, 'payment_failed.html', {'total': total_price})

    # Clear cart items to simulate purchase
    cart_items.delete()

    return render(request, 'payment_success.html', {'total': total_price})


def payment_success(request):
    return render(request, 'payment_success.html')


def payment_failed(request):
    return render(request, 'payment_failed.html')





