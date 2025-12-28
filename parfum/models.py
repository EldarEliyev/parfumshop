from django.db import models
from.choices import PERFUME_BRAND


class PerfumeCategory(models.Model):
    name = models.CharField(max_length=50)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

class Perfume(models.Model):
    brand = models.CharField(max_length=50, choices=PERFUME_BRAND,  default="afghanistan")
    name = models.CharField(max_length=50)
    description = models.TextField(null=True, blank=True)
    price = models.PositiveIntegerField(default=0)  
    has_stock = models.BooleanField(default=False)
    image = models.ImageField(upload_to="parfume_image/",  null=True, blank=True)
    volume = models.PositiveIntegerField(default=0)
    category = models.ForeignKey(PerfumeCategory, on_delete=models.CASCADE, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    def __str__(self):
        return self.brand 