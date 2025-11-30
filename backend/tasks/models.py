from django.db import models

# Create your models here.
from django.db import models

class Task(models.Model):
    title = models.CharField(max_length=200)
    due_date = models.DateField(null=True, blank=True)
    estimated_hours = models.IntegerField(default=1)
    importance = models.IntegerField(default=5)  # Range 1–10
    dependencies = models.JSONField(default=list, blank=True)

    def __str__(self):
        return self.title
