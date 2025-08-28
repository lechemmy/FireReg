from django.contrib import admin
from .models import EntryExitLog, StaffPresence, Card, APIKey

@admin.register(EntryExitLog)
class EntryExitLogAdmin(admin.ModelAdmin):
    list_display = ('user', 'event_type', 'timestamp')
    list_filter = ('event_type', 'timestamp')
    search_fields = ('user__username', 'user__first_name', 'user__last_name')
    date_hierarchy = 'timestamp'

@admin.register(StaffPresence)
class StaffPresenceAdmin(admin.ModelAdmin):
    list_display = ('user', 'is_present', 'last_entry', 'last_exit')
    list_filter = ('is_present',)
    search_fields = ('user__username', 'user__first_name', 'user__last_name')
#

@admin.register(Card)
class CardAdmin(admin.ModelAdmin):
    list_display = ('name', 'card_number', 'user', 'is_admin', 'is_fire_marshal', 'is_present', 'last_entry', 'last_exit', 'created_at')
    list_filter = ('is_admin', 'is_fire_marshal', 'is_present')
    search_fields = ('name', 'card_number', 'user__username')

@admin.register(APIKey)
class APIKeyAdmin(admin.ModelAdmin):
    list_display = ('name', 'user', 'key', 'is_active', 'created_at', 'last_used')
    list_filter = ('is_active', 'created_at')
    search_fields = ('name', 'user__username', 'key')
    readonly_fields = ('key', 'created_at', 'last_used')
