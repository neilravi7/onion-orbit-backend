from django.urls import path
from .views import CustomerAPIView

app_name = 'customer'
urlpatterns = [
    path('<uuid:user_id>/profile', CustomerAPIView.as_view(), name='customer_profile'),
]