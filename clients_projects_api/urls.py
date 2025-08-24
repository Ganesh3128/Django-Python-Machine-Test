from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ClientViewSet, AssignedProjectsList
from django.contrib import admin

router = DefaultRouter()
router.register(r'clients', ClientViewSet, basename='clients')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('core.urls')),
]

s
