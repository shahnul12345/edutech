from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static


urlpatterns=[
    path('cartdetails/', views.cart_details, name='cartDetails'),
    path('add/<int:product_id>/',views.add_cart,name='addcart'),
    path('cart_decrement/<int:product_id>/',views.min_cart,name='cart_decrement'),
    path('remove/<int:product_id>/',views.cart_delete,name='remove'),
    path('payment/', views.mock_payment_page, name='mock_payment_page'),
    path('payment/process/', views.mock_process_payment, name='mock_process_payment'),
    path('payment/success/', views.payment_success, name='payment_success'),


   ]