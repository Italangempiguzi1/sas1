from django.db import models
from apps.core.models import TimeStampedModel

class Tenant(TimeStampedModel):
    class Status(models.TextChoices):
        TRIAL = "trial", "Trial"
        ACTIVE = "active", "Active"
        SUSPENDED = "suspended", "Suspended"
        CANCELLED = "cancelled", "Cancelled"

    name = models.CharField(max_length=160)
    slug = models.SlugField(max_length=63, unique=True)
    business_type = models.CharField(max_length=80)
    status = models.CharField(max_length=16, choices=Status.choices, default=Status.TRIAL, db_index=True)
    currency = models.CharField(max_length=3, default="TZS")
    timezone = models.CharField(max_length=64, default="Africa/Dar_es_Salaam")
    email = models.EmailField()
    phone = models.CharField(max_length=32, blank=True)
    address = models.TextField(blank=True)
    logo = models.ImageField(upload_to="tenant-logos/%Y/%m/", blank=True)
    settings = models.JSONField(default=dict, blank=True)

class TenantOwnedModel(TimeStampedModel):
    tenant = models.ForeignKey(Tenant, on_delete=models.PROTECT, db_index=True)

    class Meta:
        abstract = True
