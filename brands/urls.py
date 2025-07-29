from django.urls import path
from . import views


urlpatterns = [
    path('list/', views.BrandListView.as_view(), name='brand_list'),
    path('create/',views.BrandCreateView.as_view(), name='brand_create'),
    path('detail/<int:pk>',views.BrandDetailView.as_view(), name='brand_detail'),
    path('update/<int:pk>',views.BrandUpdateView.as_view(), name='brand_update'),
    path('delete/<int:pk>',views.BrandDeleteView.as_view(), name='brand_delete'),
    
    path('api/v1/list/', views.BrandListCreateApiView.as_view(), name='brand-list-create-api-view'),
    path('api/v1/detail/<int:pk>',views.BrandRetrieveUpdateDestroyApiView.as_view(), name='brand-datail-api-view'),

    
]