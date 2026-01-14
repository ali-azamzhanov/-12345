from django.db.models import Count, Q
from django.utils.decorators import method_decorator
from django.views.decorators.cache import cache_page

from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from .models import Project, Task
from .serializers import (
    ProjectSerializer,
    TaskSerializer,
    ProjectSummarySerializer,
)
from .permissions import IsOwnerOrStaff, IsTaskOwner
from .filters import ProjectFilter


class ProjectViewSet(viewsets.ModelViewSet):
    queryset = Project.objects.all()
    serializer_class = ProjectSerializer
    filterset_class = ProjectFilter
    search_fields = ('name', 'description')
    ordering_fields = ('created_at',)
    permission_classes = (IsOwnerOrStaff,)

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)

    @method_decorator(cache_page(60))
    def list(self, request, *args, **kwargs):
        return super().list(request, *args, **kwargs)

    @action(detail=False, methods=['get'])
    def active(self, request):
        qs = self.get_queryset().filter(status='active')
        serializer = self.get_serializer(qs, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=['get'])
    def summary(self, request, pk=None):
        project = (
            Project.objects
            .filter(pk=pk)
            .annotate(
                tasks_count=Count('tasks'),
                completed_tasks_count=Count(
                    'tasks',
                    filter=Q(tasks__is_completed=True)
                )
            )
            .first()
        )
        serializer = ProjectSummarySerializer(project)
        return Response(serializer.data)


class TaskViewSet(viewsets.ModelViewSet):
    serializer_class = TaskSerializer
    permission_classes = (IsTaskOwner,)

    def get_queryset(self):
        return Task.objects.filter(project_id=self.kwargs['project_pk'])

    def perform_create(self, serializer):
        serializer.save(
            assignee=self.request.user,
            project_id=self.kwargs['project_pk'],
        )
