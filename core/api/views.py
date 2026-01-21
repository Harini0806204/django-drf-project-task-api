from rest_framework.viewsets import ModelViewSet
from .models import Project, Task
from .serializers import ProjectSerializer, TaskSerializer
class ProjectViewSet(ModelViewSet):
    queryset = Project.objects.all()
    serializer_class = ProjectSerializer
class TaskViewSet(ModelViewSet):
    serializer_class = TaskSerializer

    def get_queryset(self):
        queryset = Task.objects.select_related('project')  # efficient DB query

        # Filtering by query params
        status = self.request.query_params.get('status')
        project_id = self.request.query_params.get('project_id')
        priority_min = self.request.query_params.get('priority_min')
        due_before = self.request.query_params.get('due_date_before')
        due_after = self.request.query_params.get('due_date_after')

        if status:
            queryset = queryset.filter(status=status)
        if project_id:
            queryset = queryset.filter(project_id=project_id)
        if priority_min:
            queryset = queryset.filter(priority__gte=priority_min)
        if due_before:
            queryset = queryset.filter(due_date__lte=due_before)
        if due_after:
            queryset = queryset.filter(due_date__gte=due_after)

        # Sorting by query param 'ordering'
        ordering = self.request.query_params.get('ordering')
        if ordering:
            queryset = queryset.order_by(ordering)

        return queryset
