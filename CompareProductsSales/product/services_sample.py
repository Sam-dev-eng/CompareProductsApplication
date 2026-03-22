from apify_client import ApifyClient
from django.conf import settings

client = ApifyClient(settings.API_TOKEN)

def fetch_walmart_products(query):
    run = client.actor("apify/e-commerce-scraping-tool").call(run_input={
    "additionalProperties": False,
    "additionalPropertiesSearchEngine": False,
    "additionalReviewProperties": False,
    "keyword": query,
    "marketplaces": [
        "www.walmart.com"
    ],
    "maxProductResults": 10,
    "scrapeInfluencerProducts": False,
    "scrapeModeSearchEngine": "Products",
    "scrapeReviewsDelivery": False
})

    data_set_id = run["defaultDatasetId"]

    items = list(client.dataset(data_set_id).iterate_items())

    return items