from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.shortcuts import get_object_or_404
from .models import Client, Project
from .serializers import (
    ClientListSerializer,
    ClientDetailSerializer,
    ClientCreateUpdateSerializer,
    ProjectCreateSerializer,
    ProjectDetailSerializer,
)

class ClientViewSet(viewsets.ModelViewSet):
    queryset = Client.objects.all().select_related('created_by')
    permission_classes = [IsAuthenticated]

    def get_serializer_class(self):
        if self.action == 'list':
            return ClientListSerializer
        if self.action == 'retrieve':
            return ClientDetailSerializer
        if self.action in ['create', 'update', 'partial_update']:
            return ClientCreateUpdateSerializer
        return ClientDetailSerializer

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)

    @action(detail=True, methods=['post'], url_path='projects')
    def create_project(self, request, pk=None):
        client = get_object_or_404(Client, pk=pk)
        serializer = ProjectCreateSerializer(data=request.data, context={'request': request, 'client': client})
        serializer.is_valid(raise_exception=True)
        project = serializer.save()
        return Response(ProjectDetailSerializer(project).data, status=status.HTTP_201_CREATED)

class ProjectViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Project.objects.all().select_related('client', 'created_by').prefetch_related('users')
    serializer_class = ProjectDetailSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return super().get_queryset().filter(users=self.request.user)
