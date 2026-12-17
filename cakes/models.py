from django.db import models

# Create your models here.

class Cake(models.Model):

    name = models.CharField(max_length=100)

    description = models.TextField()

    category = models.CharField(max_length=50)

    price = models.DecimalField(
        max_digits=8,
        decimal_places=2
    )
    weight = models.CharField(max_length=20,default="1kg")
    image = models.ImageField(
        upload_to='cakes/',
        null=True,
        blank=True
    )

    is_available = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
