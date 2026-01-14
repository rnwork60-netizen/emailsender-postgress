from django.db import models

# Create your models here.
class Note(models.Model):
    name=models.CharField(max_length=20)
    message=models.TextField()
    def __str__(self):
        return self.name