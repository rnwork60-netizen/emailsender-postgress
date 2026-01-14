from rest_framework import serializers
from .models import EmailLog
class EmailLogSeriazlier(serializers.ModelSerializer):
    class Meta:
        model=EmailLog
        fields=['to_email', 'subject', 'message']