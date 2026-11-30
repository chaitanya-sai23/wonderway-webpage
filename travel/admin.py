from django.contrib import admin
from .models import Booking


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'destination',
        'check_in',
        'check_out',
        'adults',
        'children',
        'status',
        'created_at'
    )

    list_filter = ('status', 'destination')

    search_fields = ('destination',)
