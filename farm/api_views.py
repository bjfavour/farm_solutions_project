# farm/api_views.py

from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from .models import AnimalType, Batch, Expense, FeedingRecord, MortalityRecord, ShopItem
from .serializers import (
    AnimalTypeSerializer, BatchSerializer, ExpenseSerializer,
    FeedingRecordSerializer, MortalityRecordSerializer, ShopItemSerializer
)


class AnimalTypeViewSet(viewsets.ModelViewSet):
    queryset = AnimalType.objects.all()
    serializer_class = AnimalTypeSerializer
    permission_classes = [IsAuthenticated]


class BatchViewSet(viewsets.ModelViewSet):
    queryset = Batch.objects.all().order_by('-id')
    serializer_class = BatchSerializer
    permission_classes = [IsAuthenticated]

    @action(detail=True, methods=['post'])
    def move_to_shop(self, request, pk=None):
        batch = self.get_object()
        batch.move_to_shop(by_user=request.user)
        return Response({"detail": "Batch moved to shop"})


class ExpenseViewSet(viewsets.ModelViewSet):
    queryset = Expense.objects.all().order_by('-created_at')
    serializer_class = ExpenseSerializer
    permission_classes = [IsAuthenticated]


class FeedingRecordViewSet(viewsets.ModelViewSet):
    queryset = FeedingRecord.objects.all().order_by('-created_at')
    serializer_class = FeedingRecordSerializer
    permission_classes = [IsAuthenticated]


class MortalityRecordViewSet(viewsets.ModelViewSet):
    queryset = MortalityRecord.objects.all().order_by('-created_at')
    serializer_class = MortalityRecordSerializer
    permission_classes = [IsAuthenticated]

    @action(detail=True, methods=['post'])
    def approve(self, request, pk=None):
        mortality = self.get_object()
        mortality.approve(request.user)
        return Response({"detail": "Mortality approved"})


class ShopItemViewSet(viewsets.ModelViewSet):
    queryset = ShopItem.objects.all().order_by('-created_at')
    serializer_class = ShopItemSerializer
    permission_classes = [IsAuthenticated]
