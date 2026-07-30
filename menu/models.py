from django.db import models
from django.conf import settings
from uuid import uuid4
from django.utils.text import slugify

class Category(models.Model):
    id = models.UUIDField(default=uuid4, primary_key=True, editable=False)
    name = models.CharField(max_length=255)
    image = models.URLField(max_length=500)
    slug = models.SlugField(max_length=255, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'category'
        verbose_name = 'category'
        verbose_name_plural = 'categories'

    def clean(self):
        self.name = self.name.capitalize()

    def __str__(self):
        return self.name.capitalize()
    
    def __unicode__(self):
        return self.id


class FoodItem(models.Model):
    id = models.UUIDField(default=uuid4, primary_key=True, editable=False)
    name = models.CharField(max_length=255)
    slug = models.SlugField(max_length=255, unique=True)
    description = models.TextField()
    image = models.URLField(max_length=500)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    category = models.ForeignKey(Category, on_delete=models.DO_NOTHING, blank=True, null=True)
    vendor = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.DO_NOTHING, blank=True, null=True)
    updated_at = models.DateTimeField(auto_now=True)


    class Meta:
        db_table = 'menu_items'

    def clean(self):
        return self.name.capitalize()

    def __str__(self):
        return f'{self.name.capitalize()} {self.vendor.user_as_vendor.restaurant_name}'
    
    def __unicode__(self):
        return self.id
    
    def save(self, *args, **kwargs):
        self.slug = slugify(self.name)
        return super(FoodItem, self).save(*args, **kwargs)