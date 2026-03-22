from apify_client import ApifyClient
from django.conf import settings

client = ApifyClient(settings.API_TOKEN)

def run_actor(actor_id, input_data):
    run = client.actor(actor_id).call(run_input=input_data)
    data_set_id = run["defaultDatasetId"]
    return list(client.dataset(data_set_id).iterate_items())


