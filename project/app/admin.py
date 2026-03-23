from django.contrib import admin
from .models import CustomUser,FileUpload
from django.contrib.auth.admin import UserAdmin
@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    model = CustomUser
    list_display = ("username", "email", "phone_number", "is_staff", "is_active")
    search_fields = ("username", "email", "phone_number")
    ordering = ("username",)

# Optional: Customize admin site appearance
admin.site.site_header = "CARE CONSOLE PRO"
admin.site.site_title = "Admin"
admin.site.index_title = "Welcome to the Admin Dashboard"

admin.site.register(FileUpload)
