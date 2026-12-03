from django.urls import path
from products.views import ProductListCreateView, ProductDetailView



urlpatterns = [
    path('v1/', ProductListCreateView.as_view(), name='product-list-create'),
    path('v1/<int:pk>/', ProductDetailView.as_view(), name='product-detail'),
]