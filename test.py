import otc_metadata

print(otc_metadata.Services().services_by_category(category="application", environment="public", cloud_environment="swiss"))