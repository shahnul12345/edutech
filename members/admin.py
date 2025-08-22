from itertools import product

from django.contrib import admin
from .models import Member, Product
from django.contrib.auth.models import User


# Register your models here.



class MemberAdmin(admin.ModelAdmin):
    list_display = ("firstname", "lastname", "joined_date",)

class courseAdmin(admin.ModelAdmin):
    list_display = ['category','name','description','price','stock','image']
    list_editable= ['description','price','stock','image']


admin.site.register(Member, MemberAdmin)
admin.site.register(Product,courseAdmin)