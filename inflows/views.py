from django.views.generic import ListView, CreateView, DetailView
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.urls import reverse_lazy
from .models import Inflow
from .forms import InflowForm
from rest_framework import generics
from .serializers import InflowSerializer




class InflowListView(LoginRequiredMixin, PermissionRequiredMixin,  ListView):
    model = Inflow
    template_name = 'inflow_list.html'
    context_object_name = 'inflows'
    paginate_by = 10
    def get_queryset(self):
        query_set = super().get_queryset()
        product = self.request.GET.get('product')
        if product:
            query_set = query_set.filter(product__title__icontains=product)
        return query_set
    permission_required = 'inflows.view_inflow'
    
    
class InflowCreateView(LoginRequiredMixin, PermissionRequiredMixin,   CreateView):
    model = Inflow
    template_name = 'inflow_form.html'
    form_class = InflowForm
    success_url = reverse_lazy('inflow_list')
    permission_required = 'inflows.create_inflow'
    

class InflowDetailView(LoginRequiredMixin, PermissionRequiredMixin,   DetailView):
    model = Inflow
    template_name = 'inflow_detail.html'
    fields = '__all__'
    success_url = reverse_lazy('inflow_list')
    permission_required = 'inflows.view_inflow'


class InflowListCreateApiView(generics.ListCreateAPIView):
    queryset = Inflow.objects.all()
    serializer_class = InflowSerializer
   


class InflowRetrieveApiView(generics.RetrieveAPIView):
    queryset = Inflow.objects.all()
    serializer_class = InflowSerializer