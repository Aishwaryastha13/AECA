from django.contrib import admin
from aeca.members.models import membershipform

@admin.register(membershipform)
class membershipformAdmin(admin.ModelAdmin):
    list_display = ('name', 'membership_type', 'email', 'slug')
    search_fields = ('name', 'email', 'slug')
    list_filter = ('city', 'membership_type')