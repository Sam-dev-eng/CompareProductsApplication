# from product.services.scraper import run_apify_actor
#
#
# def get_amazon_products(query):
#     actor_id = "apify/e-commerce-scraping-tool"
#     input_data = {
#     "additionalProperties": False,
#     "additionalPropertiesSearchEngine": False,
#     "additionalReviewProperties": False,
#     "keyword": query,
#     "marketplaces": [
#         "www.amazon.com",
#         "www.walmart.com"
#     ],
#     "maxProductResults": 100,
#     "scrapeInfluencerProducts": False,
#     "scrapeModeSearchEngine": "Products",
#     "scrapeReviewsDelivery": False
# }
#     items = run_apify_actor(actor_id)
#     return normalize_amazon(items)
#
#
#
# def normalize_amazon(items):
#     clean_items = []
#     for item in items:
#         clean_items.append({
#             "name" : item.get("name"),
#             "price" : item.get("offers").get("price"),
#             "currency" : item.get("offers").get("priceCurrency"),
#             "description" : item.get("description"),
#             "image_url" : item.get("image"),
#             "product_url" : item.get("url"),
#             "slogan" : item.get("brand").get("slogan"),
#             "source" : "amazon"
#
#         })
#     return clean_items