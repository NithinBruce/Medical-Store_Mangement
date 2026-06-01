from rest_framework import viewsets, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.db import models as django_models
from .models import Medicine, Category
from .serializers import MedicineSerializer, CategorySerializer

class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [IsAuthenticated]

class MedicineViewSet(viewsets.ModelViewSet):
    queryset = Medicine.objects.all().order_by('-created_at')
    serializer_class = MedicineSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name', 'category__name']
    ordering_fields = ['name', 'price', 'stock', 'expiry_date']

    def get_queryset(self):
        queryset = Medicine.objects.all().order_by('-created_at')
        category = self.request.query_params.get('category')
        expired = self.request.query_params.get('expired')
        low_stock = self.request.query_params.get('low_stock')

        if category:
            queryset = queryset.filter(category__id=category)

        if expired == 'true':
            from django.utils import timezone
            queryset = queryset.filter(expiry_date__lt=timezone.now().date())

        if low_stock == 'true':
            queryset = queryset.filter(stock__lte=models.F('low_stock_threshold'))

        return queryset

    @action(detail=False, methods=['get'])
    def dashboard(self, request):
        from django.utils import timezone
        from django.db import models
        medicines = Medicine.objects.all()
        total = medicines.count()
        low_stock = medicines.filter(stock__lte=models.F('low_stock_threshold')).count()
        expired = medicines.filter(expiry_date__lt=timezone.now().date()).count()
        expiring_soon = medicines.filter(
            expiry_date__range=[
                timezone.now().date(),
                timezone.now().date() + timezone.timedelta(days=30)
            ]
        ).count()

        return Response({
            'total_medicines': total,
            'low_stock_count': low_stock,
            'expired_count': expired,
            'expiring_soon_count': expiring_soon,
        })