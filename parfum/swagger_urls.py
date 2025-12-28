from django.urls import path, include
from rest_framework.routers import DefaultRouter
from drf_yasg.views import get_schema_view
from drf_yasg import openapi
from rest_framework import permissions
from .swagger_views import *

# Router for the ViewSet
router = DefaultRouter()
router.register(r'perfumes', PerfumeViewSet, basename='perfume')

# Swagger schema view
schema_view = get_schema_view(
    openapi.Info(
        title="Perfume API",
        default_version='v1',
        description="API documentation for Perfume app",
        contact=openapi.Contact(email="support@example.com"),
        license=openapi.License(name="MIT License"),
    ),
    public=True,
    permission_classes=(permissions.AllowAny,),
)

urlpatterns = [
    path('', include(router.urls)),
    path('perfume/create/', create_perfume),
    path('perfume/<int:pk>/', perfume_detail),
    path('perfume/<int:pk>/update/', update_perfume),
    path('perfume/<int:pk>/partial-update/', partial_update_perfume),
    path('perfume/<int:pk>/delete/', delete_perfume),
    path('perfume/latest/', perfume_latest),
    path('perfume/count/', perfume_count),
    path('perfume/delete-all/', delete_all_perfume),
    path('swagger/', schema_view.with_ui('swagger', cache_timeout=0)),
    path('redoc/', schema_view.with_ui('redoc', cache_timeout=0)),
]
