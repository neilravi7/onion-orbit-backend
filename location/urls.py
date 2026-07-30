from django.urls import path
from .views import UserAddressView

app_name = 'location'

urlpatterns = [
    path('user/address', UserAddressView.as_view(), name='address_create'),
    path('user/<uuid:pk>/address', UserAddressView.as_view(), name='address_details'),
]