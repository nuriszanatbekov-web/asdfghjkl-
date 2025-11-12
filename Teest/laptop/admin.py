from django.contrib import admin

from.models import laptop

class laptopAdmin(admin.ModelAdmin):
      list_display = ("brand", "model", "price", )
      list_filter = ("brand", "model", "price",)
      search_fields = ("brand", "model", "price",)


admin.site.register(laptop, laptopAdmin)