import asyncio
from apify_client import ApifyClient
from django.conf import settings

client = ApifyClient(settings.API_TOKEN)


def run_apify_actor_sync(input_data):
    run = client.actor("apify/e-commerce-scraping-tool").call(
        run_input=input_data
    )
    dataset_id = run["defaultDatasetId"]
    return list(client.dataset(dataset_id).iterate_items())


async def run_apify_actor(input_data):
    return await asyncio.to_thread(run_apify_actor_sync, input_data)