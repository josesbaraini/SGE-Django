from django.contrib import admin
from . import models

class ProductAdmin(admin.ModelAdmin):
    list_display = ("title",)

admin.site.register(models.Product, ProductAdmin)
