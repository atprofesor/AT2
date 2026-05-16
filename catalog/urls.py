from django.urls import path
from .views import (
    ProductListView,
    ProductDetailView,
    ProductCreateView,
    ProductUpdateView,
    ProductDeleteView,
)

app_name = 'catalog'

urlpatterns = [
    path('', ProductListView.as_view(), name='product_list'),
    path('producto/nuevo/', ProductCreateView.as_view(), name='product_create'),
    path('producto/<int:pk>/', ProductDetailView.as_view(), name='product_detail'),
    path('producto/<int:pk>/editar/', ProductUpdateView.as_view(), name='product_update'),
    path('producto/<int:pk>/eliminar/', ProductDeleteView.as_view(), name='product_delete'),
]
