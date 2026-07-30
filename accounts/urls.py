from django.urls import path
app_name = 'accounts'
from .views import SignUpView, SignInView, LogoutView, ImageUploadAPIView

urlpatterns = [
    path('sign-up', SignUpView.as_view(), name='sign-up'),
    path('sign-in', SignInView.as_view(), name='sign-in'),
    path('logout', LogoutView.as_view(), name='logout'),
    path('file', ImageUploadAPIView.as_view(), name='file_upload'),
]