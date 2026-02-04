from django.db import models
from django.conf import settings
from uuid import uuid4
from helper.models import BaseModel
# Create your models here.

class Customer(models.Model):
    id = models.UUIDField(default=uuid4, primary_key=True, editable=False)
    user = models.OneToOneField(settings.AUTH_USER_MODEL, related_name="user_as_customer", on_delete=models.CASCADE, blank=True, null=True)
    name = models.CharField(max_length=120, blank=True, null=True)
    profile_image = models.URLField(max_length=500, blank=True, null=True)
    phone = models.CharField(max_length=120, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'customer'

    def __str__(self):
        return self.name


