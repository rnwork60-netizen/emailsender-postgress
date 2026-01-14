from django.db import models

# Create your models here.
class EmailLog(models.Model):
    to_email=models.EmailField()
    subject=models.CharField(max_length=100)
    message=models.TextField()
    sent_at=models.DateTimeField(auto_now_add=True)
    email=models.EmailField(null=True)
    
    def __str__(self):
        return self.to_email