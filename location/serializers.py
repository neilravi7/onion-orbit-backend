from .models import Address
from rest_framework import serializers


class AddressSerializer(serializers.ModelSerializer):
    class Meta:
        model = Address
        fields = ['id', 'address', 'is_primary', 'lat', 'long']
        read_only_fields = ['id', 'lat', 'long', 'created_at', 'updated_at']


    def create(self, validated_data):
        user = validated_data['user']
        if(validated_data.get('is_primary', True)):
            Address.objects.filter(user=user).update(is_primary=False)

        return Address.objects.create(**validated_data)
    
    def update(self, instance, validated_data):
        if(validated_data.get('is_primary', True)):
            Address.objects.filter(user=instance.user).update(is_primary=False)
        # Apply updates
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
            instance.save()
        return instance
    
