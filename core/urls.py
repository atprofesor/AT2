from django.contrib import admin
from django.urls import path, include
from django.views.generic import TemplateView
from catalog.views import CustomLoginView, CustomLogoutView, RegisterView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', TemplateView.as_view(template_name='catalog/home.html'), name='home'),
    path('catalog/', include('catalog.urls')),
    path('login/', CustomLoginView.as_view(), name='login'),
    path('logout/', CustomLogoutView.as_view(), name='logout'),
    path('register/', RegisterView.as_view(), name='register'),
]
