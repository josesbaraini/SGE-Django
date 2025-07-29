from django.views.generic import ListView, CreateView, DetailView
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.urls import reverse_lazy
from .models import Outflow
from .forms import OutflowForm
from app.metrics import get_sales_metrics
from rest_framework import generics
from .serializers import OutflowSerializer



class OutflowListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    model = Outflow
    template_name = 'outflow_list.html'
    context_object_name = 'outflows'
    paginate_by = 10
    def get_queryset(self):
        query_set = super().get_queryset()
        product = self.request.GET.get('product')
        if product:
            query_set = query_set.filter(product__title__icontains=product)
        return query_set
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['sales_metrics'] = get_sales_metrics()
        return context
    permission_required = 'outflows.view_outflow'
    
    
class OutflowCreateView(LoginRequiredMixin, PermissionRequiredMixin,  CreateView):
    model = Outflow
    template_name = 'outflow_form.html'
    form_class = OutflowForm
    success_url = reverse_lazy('outflow_list')
    permission_required = 'outflows.create_outflow'
    

class OutflowDetailView(LoginRequiredMixin, PermissionRequiredMixin,  DetailView):
    model = Outflow
    template_name = 'outflow_detail.html'
    fields = '__all__'
    success_url = reverse_lazy('outflow_list')
    permission_required = 'outflows.view_outflow'
    
    
class OutflowListCreateApiView(LoginRequiredMixin, PermissionRequiredMixin, generics.ListCreateAPIView):
    queryset = Outflow.objects.all()
    serializer_class = OutflowSerializer
   


class OutflowRetrieveApiView(LoginRequiredMixin, PermissionRequiredMixin, generics.RetrieveAPIView):
    queryset = Outflow.objects.all()
    serializer_class = OutflowSerializer