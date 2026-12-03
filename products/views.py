from rest_framework import generics

from products.models import Products
from products.serializers import ProductsSerializer
from products.permissions import IsAdminOrReadOnly
from products.paginations import ProductPagination


class ProductListCreateView(generics.ListCreateAPIView):
    queryset = Products.objects.all()
    serializer_class = ProductsSerializer
    permission_classes = [IsAdminOrReadOnly]
    pagination_class = ProductPagination


class ProductDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Products.objects.all()
    serializer_class = ProductsSerializer
    permission_classes = [IsAdminOrReadOnly]