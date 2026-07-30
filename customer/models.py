from django.db import models
from django.conf import settings
from uuid import uuid4

class Customer(models.Model):
    GENDER_CHOICES = (
        ('male', 'Male'),
        ('female', 'Female'),
    )

    id = models.UUIDField(default=uuid4, primary_key=True, editable=False)
    user = models.OneToOneField(settings.AUTH_USER_MODEL, related_name="user_as_customer", on_delete=models.CASCADE, blank=True, null=True)
    name = models.CharField(max_length=120, blank=True, null=True)
    profile_image = models.URLField(max_length=500, blank=True, null=True)
    phone = models.CharField(max_length=120, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    gender = models.CharField(max_length=15, choices=GENDER_CHOICES, null=True, blank=True)
    dob = models.DateField(null=True, blank=True)

    class Meta:
        db_table = 'customer'

    def __str__(self):
        return self.user.email
    
    def __unicode__(self):
        return self.id
    
    # def save(self, *args, **kwargs):
    #     if self.profile_image == "" and self.profile_image is None:
    #         self.profile_image = "http://placebeard.it/640x480"
    #     return super(Customer, self).save(*args, **kwargs)
    