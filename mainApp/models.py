from django.db import models
from django.conf import settings

# Create your models here.

# Create your models here.

PRIORITY_CHOICES = [
    ('Low', 'Low'),
    ('Medium', 'Medium'),
    ('High', 'High'),
    ("Critical", 'Critical'),
]
STATUS_CHOICES = [
    ('Pending', 'Pending'),
    ('In Progress', 'In Progress'),
    ('Completed', 'Completed'),
    ('On Hold', 'On Hold'),
]

    
class Task(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE,related_name='tasks')
    title = models.CharField(max_length=200)
    timeCreated = models.DateTimeField(auto_now_add=True)
    completedOrNot = models.BooleanField(default=False)
    status = models.CharField(max_length=100,choices=STATUS_CHOICES,default="Pending")
    description = models.TextField(blank=True)
    dueDate = models.DateField(null=True,blank=True)
    priority = models.CharField(max_length=50,choices=PRIORITY_CHOICES,default='Medium')
