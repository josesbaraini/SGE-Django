from rest_framework import generics
from .serializers import BrandSerializer
from django.views.generic import ListView, CreateView, UpdateView, DeleteView, DetailView
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.urls import reverse_lazy
from .models import Brand
from .forms import BrandForm


class BrandListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    model = Brand
    template_name = 'brand_list.html'
    context_object_name = 'brands'
    permission_required = 'brands.view_brand'
    paginate_by = 10
    def get_queryset(self):
        query_set = super().get_queryset()
        name = self.request.GET.get('name')
        if name:
            query_set = query_set.filter(name__icontains=name)
        return query_set
    
    
class BrandCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = Brand
    template_name = 'brand_form.html'
    form_class = BrandForm
    success_url = reverse_lazy('brand_list')
    permission_required = 'brands.create_brand'
    

class BrandDetailView(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    model = Brand
    template_name = 'brand_detail.html'
    fields = '__all__'
    success_url = reverse_lazy('brand_list')
    permission_required = 'brands.view_brand'



class BrandUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = Brand
    template_name = 'brand_update.html'
    form_class = BrandForm
    success_url = reverse_lazy('brand_list')
    permission_required = 'brands.change_brand'
 

class BrandDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = Brand
    template_name = 'brand_delete.html'
    success_url = reverse_lazy('brand_list')
    permission_required = 'brands.delete_brand'


class BrandListCreateApiView(generics.ListCreateAPIView):
    queryset = Brand.objects.all()
    serializer_class = BrandSerializer
    permission_required = 'brands.view_brand'


class BrandRetrieveUpdateDestroyApiView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Brand.objects.all()
    serializer_class = BrandSerializer
    permission_required = 'brands.view_brand'

