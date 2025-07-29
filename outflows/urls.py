from django.urls import path
from . import views


urlpatterns = [
    path('list/', views.OutflowListView.as_view(), name='outflow_list'),
    path('create/',views.OutflowCreateView.as_view(), name='outflow_create'),
    path('detail/<int:pk>',views.OutflowDetailView.as_view(), name='outflow_detail'),
    
    
    path('api/v1/list/', views.OutflowListCreateApiView.as_view(), name='outflow-list-create-api-view'),
    path('api/v1/detail/<int:pk>',views.OutflowRetrieveApiView.as_view(), name='outflow-datail-api-view'),
    
]