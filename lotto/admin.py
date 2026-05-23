from django.contrib import admin
from .models import Draw, Ticket

@admin.register(Draw)
class DrawAdmin(admin.ModelAdmin):
    list_display = ['draw_no', 'numbers', 'bonus_number', 'created_at']

@admin.register(Ticket)
class TicketAdmin(admin.ModelAdmin):
    list_display = ['user', 'numbers', 'is_auto', 'draw', 'purchased_at']