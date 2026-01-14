# mailer/urls.py
from django.urls import path
from .views import SendEmailAPIView,LogOut

urlpatterns = [
    path('send-email/', SendEmailAPIView.as_view()),
    path('logout/', LogOut.as_view(), name='logout')
]
