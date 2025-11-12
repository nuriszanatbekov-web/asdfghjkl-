from django.contrib import admin

from .models import Phone

class PhoneAdmin(admin.ModelAdmin):
    list_display = ("brand", "model", "price")
    list_filter = ("brand", "model",)
    search_fields = ("brand", "model",)


admin.site.register(Phone, PhoneAdmin)

