from django.db import models
from django.conf import settings
from uuid import uuid4
from django.contrib.postgres.fields import ArrayField


class Vendor(models.Model):
    id = models.UUIDField(default=uuid4, primary_key=True, editable=False)
    user = models.OneToOneField(settings.AUTH_USER_MODEL, related_name='user_as_vendor', on_delete=models.CASCADE, blank=True, null=True)
    name = models.CharField(max_length=120, null=True, blank=True)
    restaurant_name = models.CharField(max_length=300, null=True, blank=True)
    phone = models.CharField(max_length=120, null=True, blank=True)
    profile_image = models.URLField(max_length=500, null=True, blank=True)
    restaurant_image = models.URLField(max_length=500, null=True, blank=True)
    is_active = models.BooleanField(default=True)
    is_approve = models.BooleanField(default=True)
    rating = models.DecimalField(max_digits=10, default=1, decimal_places=2, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    cuisine_type = ArrayField(models.CharField(max_length=500), blank=True, null=True)

    class Meta:
        db_table = 'vendor'

    def __str__(self):
        return self.user.email
    
    def __unicode__(self):
        return self.id
    
    def save(self, *args, **kwargs):
        if self.profile_image == "" and self.profile_image is None:
            self.profile_image = "https://i.ibb.co/HL5hTP73/chef-12.jpg" # by default

        if self.restaurant_image == "" and self.restaurant_image is None:
            self.restaurant_image = "https://i.ibb.co/8Dzs64KJ/free-restaurant-logo-on-paper-plate-vector.jpg"

        return super(Vendor, self).save(*args, **kwargs)