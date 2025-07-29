from django.urls import path
from . import views


urlpatterns = [
    path('list/', views.SupplierListView.as_view(), name='supplier_list'),
    path('create/', views.SupplierCreateView.as_view(), name='supplier_create'),
    path('detail/<int:pk>', views.SupplierDetailView.as_view(), name='supplier_detail'),
    path('update/<int:pk>', views.SupplierUpdateView.as_view(), name='supplier_update'),
    path('delete/<int:pk>', views.SupplierDeleteView.as_view(), name='supplier_delete'),


    path('api/v1/list/', views.SupplierListCreateApiView.as_view(), name='supplier-list-create-api-view'),
    path('api/v1/detail/<int:pk>', views.SupplierRetrieveUpdateDestroyApiView.as_view(), name='supplier-datail-api-view')]
