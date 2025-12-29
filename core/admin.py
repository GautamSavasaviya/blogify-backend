from django.contrib import admin
from .models import Tag

@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug', 'is_deleted', 'created_at')
    search_fields = ('name', 'slug')
    fieldsets = (
        (None, {
            'fields': ('name', 'slug')
        }),
        ('Status & Soft Delete', {
            'fields': ('is_deleted', 'deleted_at'),
        }),
        ('Metadata', {
            'fields': ('created_at', 'updated_at'),
        }),
    )

    readonly_fields = ('created_at', 'updated_at', 'deleted_at')