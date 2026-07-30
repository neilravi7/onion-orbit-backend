from django.db import models
from uuid import uuid4
from django.conf import settings
from menu.models import FoodItem

class Order(models.Model):

    STATUS_CHOICES = (
        ('pending', 'Pending'),
        ('accepted', 'Accepted'),
        ('processing', 'Processing'),
        ('completed', 'Completed'),
        ('canceled', 'Canceled'),
        ('delivered', 'Delivered'),
    )

    id = models.UUIDField(default=uuid4, primary_key=True, editable=False)
    customer = models.ForeignKey(settings.AUTH_USER_MODEL, related_name='order_of_customer' ,on_delete=models.DO_NOTHING, blank=True, null=True)
    vendor = models.ForeignKey(settings.AUTH_USER_MODEL, related_name='order_of_vendor', on_delete=models.DO_NOTHING, blank=True, null=True)
    display_id = models.CharField(max_length=100, null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    total_amount = models.DecimalField(max_digits=10, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'order'
        verbose_name = 'order'
        verbose_name_plural = 'orders'

    def __str__(self):
        return self.display_id
    
    def __unicode__(self):
        return self.id

class OrderItem(models.Model):
    id = models.UUIDField(default=uuid4, primary_key=True, editable=False)
    order = models.ForeignKey(Order, on_delete=models.DO_NOTHING, blank=True, null=True)
    order_item = models.ForeignKey(FoodItem, on_delete=models.DO_NOTHING, blank=True, null=True)
    quantity = models.PositiveIntegerField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'order_items'


    def __unicode__(self):
        return self.id