from django.db import models


class Booking(models.Model):

    destination = models.CharField(max_length=100)

    check_in = models.DateField()

    check_out = models.DateField()

    adults = models.PositiveIntegerField(default=1)

    children = models.PositiveIntegerField(default=0)

    status = models.CharField(
        max_length=20,
        default='Pending'
    )

    created_at = models.DateTimeField(auto_now_add=True)


    def __str__(self):

        return self.destination
