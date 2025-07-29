from django.views.generic import ListView, CreateView, UpdateView, DeleteView, DetailView
from django.urls import reverse_lazy
from .models import Product
from .forms import ProductForm
from brands.models import Brand
from app.metrics import get_products_metrics
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from rest_framework import generics
from .serializers import ProductSerializer


class ProductListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):

    model = Product
    template_name = 'product_list.html'
    context_object_name = 'products'
    paginate_by = 10

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['products_metrics'] = get_products_metrics()
        context['categories'] = Product.objects.all()
        context['brands'] = Brand.objects.all()
        return context

    def get_queryset(self):
        query_set = super().get_queryset()

        title = self.request.GET.get('title')
        Product = self.request.GET.get('Product')
        brand = self.request.GET.get('brand')
        serie_number = self.request.GET.get('serie_number')
        if title:
            query_set = query_set.filter(title__icontains=title)

        if Product:
            query_set = query_set.filter(Product__id=Product)

        if brand:
            query_set = query_set.filter(brand__id=brand)
        if serie_number:
            query_set = query_set.filter(serie_number__icontains=serie_number)
        return query_set
    permission_required = 'products.view_product'


class ProductCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = Product
    template_name = 'product_form.html'
    form_class = ProductForm
    success_url = reverse_lazy('product_list')
    permission_required = 'products.create_product'


class ProductDetailView(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    model = Product
    template_name = 'product_detail.html'
    fields = '__all__'
    success_url = reverse_lazy('product_list')
    permission_required = 'products.view_product'


class ProductUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = Product
    template_name = 'product_update.html'
    form_class = ProductForm
    success_url = reverse_lazy('product_list')
    permission_required = 'products.change_product'


class ProductDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = Product
    template_name = 'product_delete.html'
    success_url = reverse_lazy('product_list')
    permission_required = 'products.delete_product'


class ProductListCreateApiView(generics.ListCreateAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer


class ProductRetrieveUpdateDestroyApiView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
