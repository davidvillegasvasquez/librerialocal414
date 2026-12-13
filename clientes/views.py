from django.shortcuts import render
from django_tenants.utils import (
    get_public_schema_name,
    get_tenant_domain_model,
    get_tenant_model,
    schema_context,
)

def landing_page(request):
    Tenant = get_tenant_model()
    Domain = get_tenant_domain_model()
    public_schema = get_public_schema_name()

    # Mantiene el protocolo (http/https) y el puerto en desarrollo (ej. :8000)
    scheme = request.scheme
    port = request.get_port()
    default_port = "443" if scheme == "https" else "80"
    port_suffix = "" if port == default_port else f":{port}"

    tenants_list = []

    with schema_context(public_schema):
        tenants = Tenant.objects.exclude(schema_name=public_schema).order_by("name")
        domains = (
            Domain.objects.filter(tenant__in=tenants)
            .order_by("tenant_id", "-is_primary", "id")
        )

        # Toma el dominio primario de cada tenant (o el primero si ninguno tiene is_primary=True)
        primary_domain_by_tenant = {}
        for domain_obj in domains:
            primary_domain_by_tenant.setdefault(domain_obj.tenant_id, domain_obj.domain)

        for tenant in tenants:
            domain = primary_domain_by_tenant.get(tenant.pk)
            if not domain:
                continue
            tenants_list.append(
                {
                    "name": tenant.name,
                    "schema_name": tenant.schema_name,
                    #Esta es una construcción manual de url:
                    "url": f"{scheme}://{domain}{port_suffix}/",
                }
            )

    return render(request, "landing.html", {"tenants": tenants_list})
