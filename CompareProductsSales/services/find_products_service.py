from product.services.amazon_products import get_amazon_products
from product.services.walmart_products import get_walmart_products


def find_products_service(request :str):
    products = [
        *get_walmart_products(request),
        *get_amazon_products(request)
                ]
    return products

