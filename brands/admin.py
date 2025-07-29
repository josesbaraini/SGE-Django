from django.contrib import admin
from . import models

class BrandAdmin(admin.ModelAdmin):
    list_display = ("name", "description", "created_at", "updated_at", 'id')
    search_fields = ("name",)
    list_filter = ("created_at", "updated_at")
    ordering = ("name",)

admin.site.register(models.Brand, BrandAdmin)