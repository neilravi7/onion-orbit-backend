from rest_framework import serializers
from .models import Customer
from location.models import Address

class CustomerSerializers(serializers.ModelSerializer):
    class Meta:
        model = Customer
        fields = ['id', 'user_id', 'name', 'profile_image', 'phone', 'gender', 'dob']
        read_only_fields = ['user_id']

    # def validate(self, attrs):
    #     data = super().validate(attrs)
    #     data['address'] = [
    #         {
    #             'address':address.address, 
    #             'lat':address.lat, 
    #             'long':address.long, 
    #             "is_primary":address.is_primary
    #         } for address in self.instance.user.user_address.all()
    #     ]
    #     return data

    def to_representation(self, instance):
        rep = super().to_representation(instance) 
        rep['address'] = [ 
            { 
                'address': address.address, 
                'lat': address.lat, 
                'long': address.long, 
                'is_primary': address.is_primary 
            } for address in instance.user.user_address.all() ] 
        return rep