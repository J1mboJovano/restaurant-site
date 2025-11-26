from django.contrib import admin
from .models import Category, MenuItem, Reservation

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'order')
    list_editable = ('order',)

@admin.register(MenuItem)
class MenuItemAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'price', 'is_visible')
    list_filter = ('category', 'is_visible')
    search_fields = ('name', 'description')

@admin.register(Reservation)
class ReservationAdmin(admin.ModelAdmin):
    list_display = ('name', 'phone', 'date', 'guests', 'is_confirmed', 'created_at')
    list_filter = ('is_confirmed', 'date')
    search_fields = ('name', 'phone')
    list_editable = ('is_confirmed',)