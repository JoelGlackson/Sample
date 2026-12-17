from django.db import models

class Shipment(models.Model):

    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('In Transit', 'In Transit'),
        ('Delivered', 'Delivered'),
        ('Delayed', 'Delayed'),
    ]

    shipment_id = models.CharField(
        max_length=20,
        unique=True
    )

    origin = models.CharField(max_length=100)

    destination = models.CharField(max_length=100)

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Pending'
    )

    expected_delivery = models.DateField()

    last_updated = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.shipment_id