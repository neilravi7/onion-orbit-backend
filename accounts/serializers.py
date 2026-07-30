from django.contrib.auth import get_user_model
# rest-framework
from rest_framework import serializers
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from django.contrib.auth.password_validation import validate_password

class UserSerializer(serializers.ModelSerializer):
    password1 = serializers.CharField(write_only=True)
    password2 = serializers.CharField(write_only=True)

    def validate(self, data):
        if data['password1'] != data['password2']:
            raise serializers.ValidationError("Password not matched")
        
        if data['is_vendor'] == data['is_customer']:
            raise serializers.ValidationError("Invalid data: vendor and customer flags cannot be the same.")
        
        return super().validate(data)
    
    def create(self, validated_data):
        data = {
            key:value for key, value in validated_data.items()
            if key not in ('password1', 'password2')
        }

        data['password'] = validated_data['password1']
        user = self.Meta.model.objects.create_user(**data)
        user.save()
        return user
    
    class Meta:
        model = get_user_model()

        fields = (
            'id', 'email', 'password1', 'password2', 'is_vendor', 'is_customer',
        )

        read_only_fields = ('id', 'password1', 'password2',)


class SignInSerializer(TokenObtainPairSerializer):
    @classmethod
    def get_token(cls, user):
        token = super().get_token(user)
        user_data = UserSerializer(user).data
        for key, value in user_data.items():
            if key != 'id':
                token[key] = value
        return token
    
    def validate(self, attrs):
        data = super().validate(attrs)
        data['user_info'] = self.user.get_user_profile()
        return data

    
