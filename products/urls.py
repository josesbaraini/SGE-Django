from django.urls import path
from . import views


urlpatterns = [
    path('list/', views.ProductListView.as_view(), name='product_list'),
    path('create/', views.ProductCreateView.as_view(), name='product_create'),
    path('detail/<int:pk>', views.ProductDetailView.as_view(), name='product_detail'),
    path('update/<int:pk>', views.ProductUpdateView.as_view(), name='product_update'),
    path('delete/<int:pk>', views.ProductDeleteView.as_view(), name='product_delete'),


    path('api/v1/list/', views.ProductListCreateApiView.as_view(), name='product-list-create-api-view'),
    path('api/v1/detail/<int:pk>', views.ProductRetrieveUpdateDestroyApiView.as_view(), name='product-datail-api-view'),
]
