from rest_framework import serializers
from .models import Project, Task


class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = '__all__'
        read_only_fields = ('assignee', 'project')


class ProjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Project
        fields = '__all__'
        read_only_fields = ('owner',)


class ProjectSummarySerializer(serializers.ModelSerializer):
    tasks_count = serializers.IntegerField()
    completed_tasks_count = serializers.IntegerField()

    class Meta:
        model = Project
        fields = (
            'id',
            'name',
            'status',
            'tasks_count',
            'completed_tasks_count',
        )
from rest_framework import serializers
from .models import Project, Task


class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = '__all__'
        read_only_fields = ('assignee', 'project')


class ProjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Project
        fields = '__all__'
        read_only_fields = ('owner',)


class ProjectSummarySerializer(serializers.ModelSerializer):
    tasks_count = serializers.IntegerField()
    completed_tasks_count = serializers.IntegerField()

    class Meta:
        model = Project
        fields = (
            'id',
            'name',
            'status',
            'tasks_count',
            'completed_tasks_count',
        )
