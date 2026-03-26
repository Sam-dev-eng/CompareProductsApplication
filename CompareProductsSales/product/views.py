from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from asgiref.sync import async_to_sync
from product.serializer import ProductSerializer
from services.find_products_service import find_products_service


@api_view(["POST"])
def product_list(request):
    serializer = ProductSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    product = serializer.validated_data["product"]
    data =  async_to_sync(find_products_service)(product)
    return Response(data, status=status.HTTP_200_OK)


