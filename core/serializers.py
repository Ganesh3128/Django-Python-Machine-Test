from rest_framework import serializers
from django.contrib.auth import get_user_model
from .models import Client, Project

User = get_user_model()

class SimpleUserSerializer(serializers.ModelSerializer):
    name = serializers.SerializerMethodField()

    class Meta:
        model = User
        fields = ('id', 'name')

    def get_name(self, obj):
        full = (obj.first_name or '').strip()
        return full if full else obj.username

class ProjectListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Project
        fields = ('id', 'project_name')

class ClientListSerializer(serializers.ModelSerializer):
    created_by = serializers.SerializerMethodField()

    class Meta:
        model = Client
        fields = ('id', 'client_name', 'created_at', 'created_by')

    def get_created_by(self, obj):
        name = (obj.created_by.first_name or '').strip()
        return name if name else obj.created_by.username

class ClientDetailSerializer(serializers.ModelSerializer):
    created_by = serializers.SerializerMethodField()
    projects = ProjectListSerializer(many=True, read_only=True)

    class Meta:
        model = Client
        fields = ('id', 'client_name', 'projects', 'created_at', 'created_by', 'updated_at')

    def get_created_by(self, obj):
        name = (obj.created_by.first_name or '').strip()
        return name if name else obj.created_by.username

class ClientCreateUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Client
        fields = ('id', 'client_name')

class ProjectDetailSerializer(serializers.ModelSerializer):
    client = serializers.CharField(source='client.client_name', read_only=True)
    users = SimpleUserSerializer(many=True, read_only=True)
    created_by = serializers.SerializerMethodField()

    class Meta:
        model = Project
        fields = ('id', 'project_name', 'client', 'users', 'created_at', 'created_by')

    def get_created_by(self, obj):
        name = (obj.created_by.first_name or '').strip()
        return name if name else obj.created_by.username

class ProjectCreateSerializer(serializers.ModelSerializer):
    users = serializers.ListField(child=serializers.IntegerField(min_value=1), write_only=True, required=False)

    class Meta:
        model = Project
        fields = ('id', 'project_name', 'users')

    def validate_users(self, value):
        if not value:
            return []
        existing_ids = set(User.objects.filter(id__in=value).values_list('id', flat=True))
        missing = [uid for uid in value if uid not in existing_ids]
        if missing:
            raise serializers.ValidationError({'users': [f'User id {m} not found' for m in missing]})
        return value

    def create(self, validated_data):
        request = self.context['request']
        client = self.context['client']
        user_ids = validated_data.pop('users', [])
        project = Project.objects.create(client=client, created_by=request.user, **validated_data)
        if user_ids:
            project.users.set(User.objects.filter(id__in=user_ids))
        return project
