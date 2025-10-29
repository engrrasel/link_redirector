from django.contrib import admin
from .models import RedirectLink

@admin.register(RedirectLink)
class RedirectLinkAdmin(admin.ModelAdmin):
    list_display = ('from_path', 'to_url', 'created_at')
    readonly_fields = ('created_at',)
