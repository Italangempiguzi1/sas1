from rest_framework.viewsets import ModelViewSet
from .models import Category, Product
from .serializers import CategorySerializer, ProductSerializer

class TenantScopedViewSet(ModelViewSet):
    def get_queryset(self): return self.queryset.filter(tenant=self.request.tenant, deleted_at__isnull=True)
    def perform_create(self, serializer): serializer.save(tenant=self.request.tenant)

class CategoryViewSet(TenantScopedViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    search_fields = ["name"]
    ordering_fields = ["name", "created_at"]

class ProductViewSet(TenantScopedViewSet):
    queryset = Product.objects.select_related("category").all()
    serializer_class = ProductSerializer
    filterset_fields = ["category", "is_active"]
    search_fields = ["name", "sku", "barcode"]
    ordering_fields = ["name", "selling_price", "quantity", "created_at"]
