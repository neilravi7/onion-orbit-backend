from django.contrib import admin
from accounts.models import User
from customer.models import Customer
from vendor.models import Vendor
from location.models import Address

admin.site.register(User)
admin.site.register(Customer)
admin.site.register(Vendor)
admin.site.register(Address)


# Register your models here.
