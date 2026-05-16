from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.contrib.auth.views import LoginView, LogoutView
from django.shortcuts import get_object_or_404
from django.urls import reverse_lazy
from django.views.generic import CreateView, ListView, DetailView, UpdateView, DeleteView
from django.contrib.auth.models import Group  # ← Agrega esta línea

from .forms import ProductoForm, RegistroForm
from .models import Producto


class CustomLoginView(LoginView):
    template_name = 'catalog/login.html'
    redirect_authenticated_user = True


class CustomLogoutView(LogoutView):
    next_page = reverse_lazy('login')


class RegisterView(CreateView):
    template_name = 'catalog/register.html'
    form_class = RegistroForm
    success_url = reverse_lazy('login')

    def form_valid(self, form):
        response = super().form_valid(form)
        
        # Asignar automáticamente al grupo "Lectores"
        grupo_lectores, _ = Group.objects.get_or_create(name='Lectores')
        self.object.groups.add(grupo_lectores)
        
        messages.success(self.request, 'Registro completado. Ya puedes iniciar sesión.')
        return response


class ProductListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    model = Producto
    template_name = 'catalog/product_list.html'
    context_object_name = 'productos'
    permission_required = 'catalog.view_producto'

    def get_queryset(self):
        return Producto.objects.filter(usuario=self.request.user)


class ProductDetailView(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    model = Producto
    template_name = 'catalog/product_detail.html'
    permission_required = 'catalog.view_producto'

    def get_queryset(self):
        return Producto.objects.filter(usuario=self.request.user)


class ProductCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = Producto
    template_name = 'catalog/product_form.html'
    form_class = ProductoForm
    permission_required = 'catalog.add_producto'

    def form_valid(self, form):
        producto = form.save(commit=False)
        producto.usuario = self.request.user
        producto.save()
        messages.success(self.request, 'Producto creado correctamente.')
        return super().form_valid(form)


class ProductOwnerOrPermissionMixin(PermissionRequiredMixin):
    def has_permission(self):
        if super().has_permission():
            return True
        producto = self.get_object()
        return producto.usuario == self.request.user


class ProductUpdateView(LoginRequiredMixin, ProductOwnerOrPermissionMixin, UpdateView):
    model = Producto
    template_name = 'catalog/product_form.html'
    form_class = ProductoForm
    permission_required = 'catalog.change_producto'

    def get_queryset(self):
        return Producto.objects.all()

    def form_valid(self, form):
        messages.success(self.request, 'Producto actualizado correctamente.')
        return super().form_valid(form)


class ProductDeleteView(LoginRequiredMixin, ProductOwnerOrPermissionMixin, DeleteView):
    model = Producto
    template_name = 'catalog/product_confirm_delete.html'
    success_url = reverse_lazy('catalog:product_list')
    permission_required = 'catalog.delete_producto'

    def get_queryset(self):
        return Producto.objects.all()

    def delete(self, request, *args, **kwargs):
        messages.success(self.request, 'Producto eliminado correctamente.')
        return super().delete(request, *args, **kwargs)
