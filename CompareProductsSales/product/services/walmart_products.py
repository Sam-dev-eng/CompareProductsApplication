# from product.services.scraper import run_apify_actor
#
#
# def get_walmart_products(query):
#     actor_id = "apify/e-commerce-scraping-tool"
#     input_data = {
#     "additionalProperties": False,
#     "additionalPropertiesSearchEngine": False,
#     "additionalReviewProperties": False,
#     "keyword": query,
#     "marketplaces": [
#         "www.walmart.com"
#     ],
#     "maxProductResults": 10,
#     "scrapeInfluencerProducts": False,
#     "scrapeModeSearchEngine": "Products",
#     "scrapeReviewsDelivery": False
# }
#     items = run_apify_actor(input_data)
#     return normalize_walmart(items)
#
#
#
# def normalize_walmart(items):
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
#             "source" : "walmart"
#
#         })
#
#     return clean_items
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
