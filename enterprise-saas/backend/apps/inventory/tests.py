import pytest
from rest_framework.test import APIRequestFactory, force_authenticate
from apps.accounts.models import User
from apps.tenancy.models import Tenant
from .models import Category, Product
from .views import ProductViewSet

@pytest.mark.django_db
def test_product_list_is_isolated_by_tenant():
    first = Tenant.objects.create(name="First", slug="first", business_type="shop", email="first@example.com")
    second = Tenant.objects.create(name="Second", slug="second", business_type="shop", email="second@example.com")
    first_category = Category.objects.create(tenant=first, name="Food")
    second_category = Category.objects.create(tenant=second, name="Food")
    Product.objects.create(tenant=first, category=first_category, name="Rice", sku="R1", cost_price=1, selling_price=2)
    Product.objects.create(tenant=second, category=second_category, name="Hidden", sku="H1", cost_price=1, selling_price=2)
    user = User.objects.create_user(username="owner", email="owner@example.com", password="long-test-password")
    request = APIRequestFactory().get("/api/v1/inventory/products/")
    request.tenant = first
    force_authenticate(request, user=user)
    response = ProductViewSet.as_view({"get": "list"})(request)
    assert response.status_code == 200
    assert response.data["count"] == 1
    assert response.data["results"][0]["name"] == "Rice"
