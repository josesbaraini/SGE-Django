from django.urls import path
from . import views


urlpatterns = [
    path('list/', views.CategoryListView.as_view(), name='category_list'),
    path('create/',views.CategoryCreateView.as_view(), name='category_create'),
    path('detail/<int:pk>',views.CategoryDetailView.as_view(), name='category_detail'),
    path('update/<int:pk>',views.CategoryUpdateView.as_view(), name='category_update'),
    path('delete/<int:pk>',views.CategoryDeleteView.as_view(), name='category_delete'),
    
    path('api/v1/list/', views.CategoryListCreateApiView.as_view(), name='category-list-create-api-view'),
    path('api/v1/detail/<int:pk>',views.CategoryRetrieveUpdateDestroyApiView.as_view(), name='category-datail-api-view'),

]