# website/models.py

from django.db import models

class AuctionItem(models.Model):
    CATEGORY_CHOICES = [
        ('car', 'Car'),
        ('motor', 'Motor'),
        ('phone', 'Phone'),
        ('computer', 'Computer'),
        ('electronics', 'Electronics'),
    ]

    title = models.CharField(max_length=200)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    price = models.DecimalField(max_digits=12, decimal_places=2)
    description = models.TextField()
    image = models.CharField(max_length=255, blank=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.title