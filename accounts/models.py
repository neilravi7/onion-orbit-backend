from django.db import models
from django.contrib.auth.models import PermissionsMixin, BaseUserManager, AbstractUser
from uuid import uuid4
from django.utils.translation import gettext_lazy as _
# Create your models here.

class UserProfileManager(BaseUserManager):
    use_in_migrations = True

    def _create_user(self, email, password, **extra_fields):
        if not email:
            raise ValueError("Email is required.")
        
        email = self.normalize_email(email=email)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self.db)
        return user
    
    def create_user(self, email, password, **extra_fields):
        extra_fields.setdefault("is_staff", False)
        extra_fields.setdefault("is_superuser", False)
        return self._create_user(email, password, **extra_fields)

    def create_superuser(self, email, password, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)

        if extra_fields.get('is_staff') is not True:
            raise ValueError("is_staff flag is off for superuser.")
        
        if extra_fields.get('is_superuser') is not True:
            raise ValueError('is_superuser flag is off for superuser.')
        
        return self._create_user(email, password, **extra_fields)
    
class User(AbstractUser, PermissionsMixin, models.Model):
    id = models.UUIDField(default=uuid4, primary_key=True, editable=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    username = None
    email = models.EmailField(_('email'), unique=True)
    is_customer = models.BooleanField(default=False)
    is_vendor = models.BooleanField(default=False)

    objects = UserProfileManager()

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = []

    class Meta:
        db_table = "accounts"
    
    def __str__(self):
        return self.email
    
    def __unicode__(self):
        return self.id
    
    def get_user_email(self):
        return self.email
    
    def get_user_role(self):
        if(self.is_customer):
            return 'customer'
        elif(self.is_vendor):
            return 'vendor'
        else:
            return None
        
    def get_user_address(self):
        return [
            {
                "id":address.id, 
                'address':address.address, 
                'lat':address.lat, 
                'long':address.long, 
                'is_primary':address.is_primary
            } for address in self.user_address.all()]
    
    def get_user_profile(self):
        user_info = {}
        if self.is_customer:
            user_info['id'] = self.id
            user_info['customer_id'] = self.user_as_customer.id
            user_info['name'] = self.user_as_customer.name
            user_info['email'] = self.email
            user_info['user_role'] = self.get_user_role()
            user_info['address'] = self.get_user_address()
        else:
            user_info['id'] = self.id
            user_info['vendor_id'] = self.user_as_vendor.id
            user_info['name'] = self.user_as_vendor.name
            user_info['email'] = self.email
            user_info['user_role'] = self.get_user_role()
            user_info['address'] = self.get_user_address()
        return user_info

        

    


    


