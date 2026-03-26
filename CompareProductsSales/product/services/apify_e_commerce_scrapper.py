import asyncio
from product.services.scraper import run_apify_actor


async def fetch_site(site, query):
    input_data = {
            "additionalProperties": False,
            "additionalPropertiesSearchEngine": False,
            "additionalReviewProperties": False,
            "keyword": query,
            "marketplaces": [
                site
            ],
            "maxProductResults": 5,
            "scrapeInfluencerProducts": False,
            "scrapeModeSearchEngine": "Products",
            "scrapeReviewsDelivery": False
        }
    result = await run_apify_actor(input_data)

    for item in result:
        item["source"] = site
    return result


async def find_result_from_apify(query):
    marketplaces = [
        "www.amazon.com",
        "www.walmart.com",
        "www.ashleyfurniture.com",
        "www.costco.com",
        "www.homedepot.com"
    ]
    result = await asyncio.gather(*[
        fetch_site(site,query) for site in marketplaces
    ])
    final_result = [item for sublist in result for item in sublist]
    return normalize_apify_result(final_result)


def normalize_apify_result(items):
    clean_items = []
    for item in items:
        clean_items.append({
            "name" : item.get("name"),
            "price" : item.get("offers").get("price"),
            "currency" : item.get("offers").get("priceCurrency"),
            "description" : item.get("description"),
            "image_url" : item.get("image"),
            "product_url" : item.get("url"),
            "slogan" : item.get("brand").get("slogan"),
            "source" : item.get("source"),
        })

    return clean_items
