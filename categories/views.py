from django.views.generic import ListView, CreateView, UpdateView, DeleteView, DetailView
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.urls import reverse_lazy
from .models import Category
from .forms import CategoryForm
from .serializers import CategorySerializer
from rest_framework import generics


class CategoryListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    model = Category
    template_name = 'category_list.html'
    context_object_name = 'categories'
    paginate_by = 10
    def get_queryset(self):
        query_set = super().get_queryset()
        name = self.request.GET.get('name')
        if name:
            query_set = query_set.filter(name__icontains=name)
        return query_set
    permission_required = 'categories.view_category'
    
class CategoryCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = Category
    template_name = 'category_form.html'
    form_class = CategoryForm
    success_url = reverse_lazy('category_list')
    permission_required = 'categories.create_category'
    

class CategoryDetailView(DetailView):
    model = Category
    template_name = 'category_detail.html'
    fields = '__all__'
    success_url = reverse_lazy('category_list')
    permission_required = 'categories.view_category'



class CategoryUpdateView(LoginRequiredMixin, PermissionRequiredMixin , UpdateView):
    model = Category
    template_name = 'category_update.html'
    form_class = CategoryForm
    success_url = reverse_lazy('category_list')
    permission_required = 'categories.change_category'
    
    
class CategoryDeleteView(LoginRequiredMixin, PermissionRequiredMixin , DeleteView):
    model = Category
    template_name = 'category_delete.html'
    success_url = reverse_lazy('category_list')
    permission_required = 'categories.delete_category'




class CategoryListCreateApiView(generics.ListCreateAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
   


class CategoryRetrieveUpdateDestroyApiView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer

    

