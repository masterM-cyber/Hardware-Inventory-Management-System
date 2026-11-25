from django.db import models
from django.conf import settings


class Product(models.Model):
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name='products'
    )

    name = models.CharField(max_length=150)

    category = models.CharField(max_length=100)

    purchase_price = models.DecimalField(
        max_digits=10, decimal_places=2
    )

    selling_price = models.DecimalField(
        max_digits=10, decimal_places=2
    )

    quantity = models.PositiveIntegerField(default=0)

    minimum_stock = models.PositiveIntegerField(default=5)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class Invoice(models.Model):

    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name='invoices'
    )

    total_amount = models.DecimalField(
        max_digits=15, decimal_places=2, default=0
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Invoice {self.id}"


class Sale(models.Model):
    invoice = models.ForeignKey(
        Invoice,
        on_delete=models.PROTECT,
        related_name='items',
        null=True,
        blank=True
    )

    product = models.ForeignKey(
        Product,
        on_delete=models.PROTECT
    )

    quantity = models.PositiveIntegerField()

    selling_price = models.DecimalField(
        max_digits=10, decimal_places=2
    )

    purchase_price = models.DecimalField(
        max_digits=10, decimal_places=2
    )

    total_amount = models.DecimalField(
        max_digits=15, decimal_places=2
    )

    profit = models.DecimalField(
        max_digits=15, decimal_places=2
    )

    sold_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.product.name} - {self.quantity}"