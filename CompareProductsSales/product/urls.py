from django.urls import path
from product.views import product_list

urlpatterns = [
    path("compare/",product_list,name="compare"),
]