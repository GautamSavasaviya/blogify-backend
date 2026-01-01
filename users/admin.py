from django.contrib import admin
from .models import UserProfile

# Register your models here.
@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'display_name', 'is_active', 'is_deleted', 'created_at', 'updated_at')
    search_fields = ('user__username', 'display_name', 'location', 'profession')
    list_filter = ('is_active', 'is_deleted', 'created_at', 'updated_at')
    readonly_fields = ('uuid', 'created_at', 'updated_at', 'deleted_at')

