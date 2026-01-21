from rest_framework import serializers
from .models import Project, Task
from datetime import date

# Project Serializer
class ProjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Project
        fields = '__all__'

# Task Serializer
class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = '__all__'

    # Validate priority (1-5)
    def validate_priority(self, value):
        if value < 1 or value > 5:
            raise serializers.ValidationError("Priority must be between 1 and 5")
        return value

    # Validate due date (cannot be in past)
    def validate_due_date(self, value):
        if value < date.today():
            raise serializers.ValidationError("Due date cannot be in the past")
        return value

    # Validate unique task title per project
    def validate(self, data):
        project = data['project']
        title = data['title']

        if Task.objects.filter(project=project, title=title).exists():
            raise serializers.ValidationError("Task title must be unique within the project")

        return data
