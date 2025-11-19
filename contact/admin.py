from django.contrib import admin

from .models import *


@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    # Admin list view ma dekhaune columns
    list_display = ('name', 'email', 'number', 'message')

    # Search option
    search_fields = ('name', 'email', 'number')
