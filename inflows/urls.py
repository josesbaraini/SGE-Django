from django.urls import path
from . import views


urlpatterns = [
    path('list/', views.InflowListView.as_view(), name='inflow_list'),
    path('create/',views.InflowCreateView.as_view(), name='inflow_create'),
    path('detail/<int:pk>',views.InflowDetailView.as_view(), name='inflow_detail'),


    path('api/v1/list/', views.InflowListCreateApiView.as_view(), name='inflow-list-create-api-view'),
    path('api/v1/detail/<int:pk>',views.InflowRetrieveApiView.as_view(), name='inflow-datail-api-view'),
    
]