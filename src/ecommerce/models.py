from django.conf import settings
from django.db import models
from .validators import validate_blocked_words
from base.models import BasePublishModel
from django.db.models.signals import pre_save
from django.utils.text import slugify


# Create your models here.
# [(valor_en_db, valor para el usuario)]
# PUBLISH_STATE_CHOICES = [
#     ("BR", "Borrador"),
#     ("PB", "Publicado"),
#     ("PR", "Privado")
# ]

# class ProductModel(models.Model):
#     title = models.TextField()
#     price = models.FloatField()
#     description = models.TextField(default="NA") #Si no se agrega una descripcion, se asigna un valor por defecto
#     seller = models.TextField(default="NA")
#     color = models.TextField(default="NA")
#     product_dimensions = models.TextField(default="NA")
#     state = models.CharField(max_length=2, choices=PUBLISH_STATE_CHOICES, default="BR")

#     def save(self, *args, **kwargs):
#         self.title = validate_blocked_words(self.title)
#         self.description = validate_blocked_words(self.description)
#         self.seller = validate_blocked_words(self.seller)
#         self.color = validate_blocked_words(self.color)
#         self.product_dimensions = validate_blocked_words(self.product_dimensions)
#         super().save(*args, **kwargs)
#     def is_published(self):
#         return self.state == "PB"

User = settings.AUTH_USER_MODEL

class ProductModel(BasePublishModel):
        
    title = models.TextField()
    price = models.FloatField()
    description = models.TextField(default="NA") #Si no se agrega una descripcion, se asigna un valor por defecto
    seller = models.TextField(default="NA")
    color = models.TextField(default="NA")
    product_dimensions = models.TextField(default="NA")
    slug= models.SlugField(null=True, blank=True, db_index=True)
    user = models.ForeignKey(User, null=True, on_delete=models.SET_NULL)

    def get_absolute_url(self):
        return f"/products/{self.slug}/"

    def save(self, *args, **kwargs):
        self.title = validate_blocked_words(self.title)
        self.description = validate_blocked_words(self.description)
        self.seller = validate_blocked_words(self.seller)
        self.color = validate_blocked_words(self.color)
        self.product_dimensions = validate_blocked_words(self.product_dimensions)
        super().save(*args, **kwargs)
def slugify_pre_save(sender, instance, *args, **kwargs):
    if instance.slug is None or instance.slug == "":
        new_slug = slugify(instance.title)
        MyClass = instance.__class__
        qs= MyClass.objects.filter(slug__startswith=new_slug).exclude(pk=instance.id)
        if qs.count() == 0:
            instance.slug = new_slug
        else:
            instance.slug = f"{new_slug}-{qs.count()}"
            
pre_save.connect(slugify_pre_save, sender=ProductModel)            
