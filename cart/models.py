from django.db import models
from django.conf import settings
from menu.models import FoodItem
from uuid import uuid4

class Cart(models.Model):
    id = models.UUIDField(default=uuid4, primary_key=True, editable=False)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, related_name='user_cart', on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    
    class Meta:
        db_table = 'user_cart'

    def __str__(self):
        return f"{self.user.user_as_customer.name.capitalize()}_CART's"
    
    def clean(self):
        return self.user.user_as_customer.name.capitalize()
    

class CartItem(models.Model):
    id = models.UUIDField(default=uuid4, primary_key=True, editable=False)
    cart = models.ForeignKey(Cart, on_delete=models.DO_NOTHING)
    cart_item = models.ForeignKey(FoodItem, on_delete=models.DO_NOTHING)
    quantity = models.PositiveIntegerField()
    cart_total = models.DecimalField(max_digits=10, default=0.0, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'cart_items'
    
    def __str__(self):
        return self.cart
    
    # def save(self, *args, **kwargs):
    #     return super(CartItem, self).save(*args, **kwargs)




