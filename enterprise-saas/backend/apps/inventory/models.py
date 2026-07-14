from django.db import models
from apps.tenancy.models import TenantOwnedModel

class Category(TenantOwnedModel):
    name = models.CharField(max_length=120)
    class Meta:
        constraints = [models.UniqueConstraint(fields=["tenant", "name"], name="uq_category_tenant_name")]

class Product(TenantOwnedModel):
    name = models.CharField(max_length=180)
    sku = models.CharField(max_length=80)
    barcode = models.CharField(max_length=80, blank=True)
    category = models.ForeignKey(Category, on_delete=models.PROTECT, related_name="products")
    cost_price = models.DecimalField(max_digits=18, decimal_places=2)
    selling_price = models.DecimalField(max_digits=18, decimal_places=2)
    quantity = models.DecimalField(max_digits=18, decimal_places=3, default=0)
    reorder_level = models.DecimalField(max_digits=18, decimal_places=3, default=0)
    is_active = models.BooleanField(default=True)
    class Meta:
        ordering = ["name", "id"]
        constraints = [models.UniqueConstraint(fields=["tenant", "sku"], name="uq_product_tenant_sku")]
        indexes = [models.Index(fields=["tenant", "name"]), models.Index(fields=["tenant", "barcode"])]
