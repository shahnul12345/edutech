from django.contrib.auth.models import User
from django.db import models
from django.db import models
from django.db import models
from members.models import Product

class Cartlist(models.Model):
    cart_id = models.CharField(max_length=250, unique=True)
    date_added = models.DateTimeField(auto_now_add=True)
# Create your models here.
    def __str__(self):
        return str(self.cart_id)

class items(models.Model):
    prodt = models.ForeignKey(Product, on_delete=models.CASCADE)
    quan = models.PositiveIntegerField(default=1)
    cart = models.ForeignKey(Cartlist, on_delete=models.CASCADE)
    active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.prodt} (Qty: {self.quan})"


