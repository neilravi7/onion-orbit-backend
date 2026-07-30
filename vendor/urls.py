from django.urls import path
from .views import VendorAPIView

app_name = 'vendor'

urlpatterns = [
    path('<uuid:user_id>/profile', VendorAPIView.as_view(), name='vendor_profile'),
    path('list', VendorAPIView.as_view(), name='vendor_list'),
]