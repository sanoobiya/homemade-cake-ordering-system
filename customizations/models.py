from django.db import models
from django.conf import settings

# Create your models here.


class CustomizationRequest(models.Model):

    STATUS_CHOICES = (
        ('pending', 'Pending'),
        ('quoted', 'Quoted'),
        ('accepted', 'Accepted'),
        ('rejected', 'Rejected'),
        ('cancelled', 'Cancelled'),
    )

    customer = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    flavour = models.CharField(max_length=100)

    weight = models.CharField(max_length=20)

    size = models.CharField(max_length=50)

    description = models.TextField()

    reference_image = models.ImageField(
        upload_to='customization/',
        null=True,
        blank=True
    )

    quoted_price = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        null=True,
        blank=True
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='pending'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Customization Request - {self.customer.username}"

