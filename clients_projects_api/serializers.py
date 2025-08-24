from rest_framework import serializers
from django.contrib.auth import get_user_model
from core.models import Client, Project

User = get_user_model()

class UserNestedSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('id', 'username')

class ProjectSerializer(serializers.ModelSerializer):
    users = UserNestedSerializer(read_only=True, many=True)
    created_by = serializers.CharField(source='created_by.username', read_only=True)
    client = serializers.CharField(source='client.client_name', read_only=True)

    class Meta:
        model = Project
        fields = ('id', 'project_name', 'client', 'users', 'created_at', 'created_by')

class ProjectCreateSerializer(serializers.ModelSerializer):

    users = serializers.ListField(child=serializers.JSONField(), write_only=True)

    class Meta:
        model = Project
        fields = ('id', 'project_name', 'users', 'created_at', 'created_by')

    def create(self, validated_data):
        raw_users = validated_data.pop('users', [])
    
        ids = []
        for u in raw_users:
            if isinstance(u, dict):
                if 'id' in u:
                    ids.append(u['id'])
            else:
                
                ids.append(u)
        users_qs = User.objects.filter(id__in=ids)
        project = Project.objects.create(**validated_data)
        project.users.set(users_qs)
        return project

class ClientSerializer(serializers.ModelSerializer):
    created_by = serializers.CharField(source='created_by.username', read_only=True)
    projects = serializers.SerializerMethodField()

    class Meta:
        model = Client
        fields = ('id', 'client_name', 'projects', 'created_at', 'created_by', 'updated_at')

    def get_projects(self, obj):
        return [{'id': p.id, 'name': p.project_name} for p in obj.projects.all()]
