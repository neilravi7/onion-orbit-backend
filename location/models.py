from django.db import models
from django.conf import settings
import geocoder
from uuid import uuid4

# Create your models here.
class Address(models.Model):
    id = models.UUIDField(default=uuid4, primary_key=True, editable=False)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, related_name='user_address', on_delete=models.CASCADE, null=True, blank=True)
    address = models.TextField(null=True, blank=True)
    is_primary = models.BooleanField(default=False, null=True, blank=True)
    lat = models.FloatField(null=True, blank=True)
    long = models.FloatField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "address"

    def __str__(self):
        return self.address
    
    def __unicode__(self):
        return self.id
    
    def save(self, *args, **kwargs):
        g = geocoder.mapbox(self.address, key=settings.MAPBOX_KEY)
        self.lat = g.lat
        self.long = g.lng
        return super(Address, self).save(*args, **kwargs)