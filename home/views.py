from django.shortcuts import render
from django.shortcuts import get_object_or_404
from rest_framework import generics
from rest_framework.views import APIView
from rest_framework.response import Response
from products.models import Category, Products
from products.serializers import ProductsSerializerV3
from home.serializers import CategorySerializer








class CategoryListView(generics.ListAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer


class CategoryProductsView(APIView):
    def get(self, request, category_id):
        category = get_object_or_404(Category, id=category_id)
        products = Products.objects.filter(category=category)
        serializer = ProductsSerializerV3(products, many=True)
        return Response(serializer.data)


class ProductSearchView(APIView):
    def get(self, request):
        search_word = request.query_params.get('q', '')

        products = Products.objects.filter(
            name__icontains=search_word
        )

        serializer = ProductsSerializerV3(products, many=True)
        return Response(serializer.data)
