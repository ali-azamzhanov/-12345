from django.urls import path, include
from rest_framework_nested import routers
from rest_framework.authtoken.views import obtain_auth_token
from .views import ProjectViewSet, TaskViewSet

router = routers.SimpleRouter()
router.register('projects', ProjectViewSet)

tasks_router = routers.NestedSimpleRouter(
    router, 'projects', lookup='project'
)
tasks_router.register('tasks', TaskViewSet, basename='project-tasks')

urlpatterns = [
    path('api/', include(router.urls)),
    path('api/', include(tasks_router.urls)),
    path('api/auth/token/', obtain_auth_token),
]
