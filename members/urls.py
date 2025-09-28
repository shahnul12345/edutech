from django.conf import settings
from django.conf.urls.static import static
from django.contrib.auth.views import LoginView
from django.urls import path
from . import views
from django.urls import path
from .views import register, login_view
from .views import product_list

urlpatterns = [
    path('members/', views.members, name='members'),
    path('members/details/<int:id>', views.details, name='details'),
    path('', views.home, name='home'),
    path('register/',register, name='register'),

    path("login/", login_view, name="login"),


    path('product_list/',views.product_list, name='product_list'),
    path('search',views.searching,name='search'),
    path('contact',views.contact_view,name='contact')
]


