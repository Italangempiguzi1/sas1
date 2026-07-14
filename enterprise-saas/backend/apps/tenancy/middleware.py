from django.conf import settings
from django.http import JsonResponse
from .context import current_tenant
from .models import Tenant

PUBLIC_PREFIXES = ("/health/", "/admin/", "/api/schema/", "/api/v1/auth/register")

class TenantResolutionMiddleware:
    def __init__(self, get_response): self.get_response = get_response

    def __call__(self, request):
        if request.path.startswith(PUBLIC_PREFIXES):
            return self.get_response(request)
        host = request.get_host().split(":")[0]
        slug = request.headers.get("X-Tenant")
        if not slug and host.endswith(settings.TENANT_BASE_DOMAIN):
            candidate = host.removesuffix(f".{settings.TENANT_BASE_DOMAIN}")
            slug = candidate if candidate != host else None
        try:
            tenant = Tenant.objects.get(slug=slug, status__in=[Tenant.Status.TRIAL, Tenant.Status.ACTIVE])
        except Tenant.DoesNotExist:
            return JsonResponse({"success": False, "error": {"code": "TENANT_NOT_FOUND"}}, status=404)
        request.tenant = tenant
        token = current_tenant.set(tenant)
        try: return self.get_response(request)
        finally: current_tenant.reset(token)
