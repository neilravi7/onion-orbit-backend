from django.db.models.signals import post_save
from django.dispatch import receiver

from django.contrib.auth import get_user_model
from customer.models import Customer
from vendor.models import Vendor

User = get_user_model()
@receiver(post_save, sender=User)
def post_save_user(sender, instance, created, **kwargs):
    try:
        if created:
            if instance.is_customer:
                Customer.objects.create(user=instance)
                print("New Customer added with default details.")
            elif instance.is_vendor:
                Vendor.objects.create(user=instance)
                print("New Vendor added with default details.")

            else:
                print("Admin created")

    except Exception as e:
        print("An Error occurred in post_save signal")