from rest_framework import serializers
from .models import Vendor

class VendorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Vendor
        fields = ['id', 'user_id', 'name', 'restaurant_name', 'profile_image', 'rating', 'cuisine_type', 'restaurant_image', 'is_active' ,'is_approve', 'created_at', 'updated_at']
        read_only_fields = ['id', 'user_id', 'is_approve', 'created_at', 'updated_at']