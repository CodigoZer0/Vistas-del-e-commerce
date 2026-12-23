import os
from django.conf import settings
from django.db import models
from decimal import Decimal
from django.db.models.signals import pre_save, post_save

User = settings.AUTH_USER_MODEL
# Create your models here.
def upload_image_path(instance, filename):
    base_name = os.path.basename(filename)
    return f"products/{base_name}"

class Product(models.Model):
    user = models.ForeignKey(User, blank=True, null=True, on_delete=models.SET_NULL)
    title = models.CharField(max_length=120)
    slug = models.SlugField(unique=True)
    description = models.TextField()
    price = models.DecimalField(decimal_places=2, max_digits=20, default=39.99)
    image = models.ImageField(upload_to=upload_image_path, null=True, blank=True)
    featured = models.BooleanField(default=False)
    active = models.BooleanField(default=True)
    timestamp = models.DateTimeField(auto_now_add=True)
    is_digital = models.BooleanField(default=False)

    def get_absolute_url(self):
        return f"/products/products/{self.slug}"
    def get_edit_url(self):
        return f"/products/my-products/{self.slug}"
    def get_delete_url(self):
        return f"/products/my-products/{self.slug}/delete"

    def __str__(self):
        return self.title

class DigitalProduct(Product):
    class Meta:
        proxy = True
