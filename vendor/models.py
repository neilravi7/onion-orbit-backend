from django.db import models
from django.conf import settings
from helper.models import BaseModel
# Create your models here.

class Vendor(BaseModel):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, related_name='user_as_vendor', on_delete=models.CASCADE, blank=True, null=True)
    name = models.CharField(max_length=120, null=True, blank=True)
    restaurant_name = models.CharField(max_length=300, null=True, blank=True)
    phone = models.CharField(max_length=120, null=True, blank=True)
    profile_image = models.URLField(max_length=500, null=True, blank=True)
    restaurant_image = models.URLField(max_length=500, null=True, blank=True)
    is_active = models.BooleanField(default=True)
    is_approve = models.BooleanField(default=True)
    rating = models.IntegerField(default=1, null=True, blank=True)


