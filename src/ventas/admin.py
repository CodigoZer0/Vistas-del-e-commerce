from django.contrib import admin

from .models import ItemCarrito, ProductoModel

admin.site.register(ProductoModel)
admin.site.register(ItemCarrito)
