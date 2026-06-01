from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import MedicineViewSet, CategoryViewSet

router = DefaultRouter()
router.register(r'medicines', MedicineViewSet, basename='medicine')
router.register(r'categories', CategoryViewSet, basename='category')

urlpatterns = [
    path('', include(router.urls)),
]