from django.shortcuts import render, redirect, get_object_or_404
from members.models import Product
from .models import Cartlist, items
from django.core.exceptions import ObjectDoesNotExist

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

# Add to Cart View
def add_cart(request, product_id):
    prod = get_object_or_404(Product, id=product_id)
    try:
        ct = Cartlist.objects.get(cart_id=c_id(request))
    except Cartlist.DoesNotExist:
        ct = Cartlist.objects.create(cart_id=c_id(request))

    try:
        c_items = items.objects.get(prodt=prod, cart=ct)
        if int(c_items.quan) < int(c_items.prodt.stock):

            c_items.quan += 1
            c_items.save()
    except items.DoesNotExist:
        c_items = items.objects.create(prodt=prod, quan=1, cart=ct)
    return redirect('cartDetails')

# (Optional) Placeholder views
def min_cart(request, product_id):
    ct = Cartlist.objects.get(cart_id=c_id(request))
    prod = get_object_or_404(Product, id=product_id)
    c_items = items.objects.get(prodt=prod, cart=ct)
    if c_items.quan>1:
       c_items.quan -= 1
       c_items.save()
    else:
        c_items.delete()
    return redirect('cartDetails')

def cart_delete(request, product_id):
    ct = Cartlist.objects.get(cart_id=c_id(request))
    prod = get_object_or_404(Product, id=product_id)
    c_items = items.objects.get(prodt=prod, cart=ct)
    c_items.delete()
    return redirect('cartDetails')
