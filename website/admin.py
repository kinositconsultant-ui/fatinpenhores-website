from django.contrib import admin
from .models import AuctionItem

@admin.register(AuctionItem)
class AuctionItemAdmin(admin.ModelAdmin):
    list_display = (
        'title',
        'category',
        'price',
        'is_active'
    )

    list_filter = (
        'category',
        'is_active'
    )

    search_fields = (
        'title',
        'description'
    )