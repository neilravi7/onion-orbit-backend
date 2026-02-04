from django.db import models
from django.contrib.auth.models import AbstractUser,BaseUserManager, PermissionsMixin
from django.utils.translation import gettext_lazy as _
from helper.models import BaseModel

class UserProfileManager(BaseUserManager):
    use_in_migrations = True

    def _create_user(self, email, password, **extra_fields):
        if not email:
            raise ValueError("Email Required")
        
        email = self.normalize_email(email=email)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user
    
    def create_user(self, email, password=None, **extra_fields):
        extra_fields.setdefault('is_staff', False)
        extra_fields.setdefault('is_superuser', False)
        return self._create_user(email, password, extra_fields)
    
    def create_superuser(self, email, password, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)

        if extra_fields.get("is_staff") is not True:
            raise ValueError("Super User is staff user")
        if extra_fields.get("is_superuser") is not True:
            raise ValueError("is_superuser flag is false")
        
        return self._create_user(email, password, **extra_fields)

class User(BaseModel, AbstractUser, PermissionsMixin):
    username = None
    email = models.EmailField(_("email address"), unique=True)
    is_vendor = models.BooleanField(default=False)
    is_customer = models.BooleanField(default=False)

    objects = UserProfileManager()

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = []

    class Meta:
        db_table='accounts'

    def __str__(self):
        return self.email
        
    def __unicode__(self):
        return self.id