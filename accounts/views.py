from django.contrib.auth import get_user_model

# Serializers
from .serializers import UserSerializer, SignInSerializer

# rest-framework
from rest_framework import generics
from rest_framework.views import APIView
from rest_framework_simplejwt.views import TokenObtainPairView
# from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from rest_framework import status
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.tokens import BlacklistedToken, OutstandingToken


# Permissions
from rest_framework.permissions import IsAuthenticated

# File Uploads
import requests
from django.conf import settings
from rest_framework.parsers import MultiPartParser, FormParser


# User Model
User = get_user_model()

# API'S
class SignUpView(generics.CreateAPIView):
    """User Signup View
    """    
    queryset = User.objects.all()
    serializer_class = UserSerializer


class SignInView(TokenObtainPairView):
    serializer_class = SignInSerializer


class LogoutView(APIView):
    permission_classes = (IsAuthenticated,)
    def post(self, request):
        try:
            refresh_token = request.data["refresh"]
            token = RefreshToken(refresh_token)
            token.blacklist()
            return Response({"message":"user logout"}, status=status.HTTP_205_RESET_CONTENT)
        except Exception as e:
            return Response({"message":str(e)} , status=status.HTTP_400_BAD_REQUEST)
        

class LogoutAllView(APIView):
    permission_classes = (IsAuthenticated,)

    def post(self, request):
        tokens = OutstandingToken.objects.filter(user_id=request.user.id)
        
        for token in tokens:
            t, _ = BlacklistedToken.objects.get_or_create(token=token)

        return Response(status=status.HTTP_205_RESET_CONTENT)


class ImageUploadAPIView(APIView):
    parser_classes = (MultiPartParser, FormParser)

    def post(self, request, *args, **kwargs):
        file = request.FILES.get("file")
        category = request.POST.get("category")  # e.g. restaurant, customer, vendor

        if not file:
            return Response({"error": "No file uploaded"}, status=400)

        url = f"https://api.imgbb.com/1/upload?key={settings.IMGBB_API_KEY}"
        files = {"image": file}
        data = {}

        if category and category in settings.IMGBB_ALBUMS:
            data["album"] = settings.IMGBB_ALBUMS[category]

        response = requests.post(url, files=files, data=data)
        data = response.json()

        if response.status_code == 200:
            return Response({"url": data["data"]["url"]}, status=201)
        else:
            return Response({"error": data}, status=response.status_code)





