from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.core.mail import send_mail
from .serializers import EmailLogSeriazlier
from rest_framework.permissions import IsAuthenticated
# Create your views here.
class SendEmailAPIView(APIView):
    permission_classes = [IsAuthenticated]
    def post(self,request):
        serializer=EmailLogSeriazlier(data=request.data)
        if serializer.is_valid():
            data=serializer.validated_data
            send_mail(
                subject=data['subject'],
                message=data['message'],
                from_email=None,
                recipient_list=[data['to_email']],
                fail_silently=False,
            )
            serializer.save()
            return Response({"message":"email sent successfully"})
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
class LogOut(APIView):
    def logout(self,request):
        refresh_token = request.data["refresh"]
        token = RefreshToken(refresh_token)
        token.blacklist() 