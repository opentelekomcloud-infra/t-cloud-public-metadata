import otc_metadata
import json


print(json.dumps(otc_metadata.services.Services().all_services_by_cloud_environment(cloud_environment="eu_de",environments=["public","internal","hidden"])))