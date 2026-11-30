from django import forms
from django.utils import timezone

from .models import Booking


class BookingForm(forms.ModelForm):

    class Meta:

        model = Booking

        fields = [
            'destination',
            'check_in',
            'check_out',
            'adults',
            'children'
        ]

    def clean(self):

        cleaned_data = super().clean()

        check_in = cleaned_data.get('check_in')

        check_out = cleaned_data.get('check_out')

        if check_in and check_in < timezone.localdate():

            self.add_error(
                'check_in',
                'Check-in date cannot be in the past.'
            )

        if check_in and check_out and check_out <= check_in:

            self.add_error(
                'check_out',
                'Check-out must be after check-in.'
            )

        return cleaned_data