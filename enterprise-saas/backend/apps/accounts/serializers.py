from django.db import transaction
from rest_framework import serializers
from apps.tenancy.models import Tenant
from .models import Membership, Role, User

class RegistrationSerializer(serializers.Serializer):
    business_name = serializers.CharField(max_length=160)
    business_type = serializers.CharField(max_length=80)
    tenant_slug = serializers.SlugField(max_length=63)
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True, min_length=12)
    first_name = serializers.CharField(max_length=150)
    last_name = serializers.CharField(max_length=150)

    def validate_tenant_slug(self, value):
        if Tenant.objects.filter(slug=value).exists(): raise serializers.ValidationError("This business address is unavailable.")
        return value

    @transaction.atomic
    def create(self, data):
        tenant = Tenant.objects.create(name=data["business_name"], slug=data["tenant_slug"], business_type=data["business_type"], email=data["email"])
        user = User.objects.create_user(username=data["email"], email=data["email"], password=data["password"], first_name=data["first_name"], last_name=data["last_name"])
        role = Role.objects.create(tenant=tenant, name="Owner", permissions=["*"], is_system=True)
        Membership.objects.create(tenant=tenant, user=user, role=role)
        return {"tenant": tenant, "user": user}
