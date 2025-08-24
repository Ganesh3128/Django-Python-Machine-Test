from rest_framework import viewsets, status, generics
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from core.models import Client, Project
from .serializers import ClientSerializer, ProjectSerializer, ProjectCreateSerializer

class ClientViewSet(viewsets.ModelViewSet):
    queryset = Client.objects.all().order_by('-created_at')
    serializer_class = ClientSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)

    @action(detail=True, methods=['post'], url_path='projects')
    def create_project(self, request, pk=None):
        client = self.get_object()
        data = request.data.copy()
        
        serializer = ProjectCreateSerializer(data=data)
        if serializer.is_valid():
            project = serializer.save(client=client, created_by=request.user)
            out = ProjectSerializer(project, context={'request': request}).data
            return Response(out, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class AssignedProjectsList(generics.ListAPIView):
    serializer_class = ProjectSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Project.objects.filter(users=self.request.user).select_related('client','created_by').prefetch_related('users')
