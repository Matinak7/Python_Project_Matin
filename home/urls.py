from django.urls import path
from home.views import CategoryListView, CategoryProductsView, ProductSearchView







urlpatterns = [
    path('categories/', CategoryListView.as_view()),
    path('categories/<int:category_id>/products/', CategoryProductsView.as_view()),
    path('search/', ProductSearchView.as_view()),
]