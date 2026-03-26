from product.services.apify_e_commerce_scrapper import find_result_from_apify


async def find_products_service(request :str):
    products = await find_result_from_apify(request)
    return products

