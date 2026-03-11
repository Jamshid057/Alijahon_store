from django.contrib import admin

from accounts.models import City, CustomUser, Region


@admin.register(CustomUser)
class CustomUserAdmin(admin.ModelAdmin):
    list_display = ("full_name", "phone_number", "role", "is_active", "is_staff")


admin.site.register(Region)
admin.site.register(City)
