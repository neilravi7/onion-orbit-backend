
from rest_framework import permissions
from rest_framework.views import APIView
from rest_framework.generics import ListAPIView
from .models import Address
from .serializers import AddressSerializer
from django.http import Http404
from rest_framework.response import Response
from rest_framework import status
from onion_orbit.permissions import IsOwner

class UserAddressListView(ListAPIView):
    serializer_class = AddressSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Address.objects.filter(user=self.request.user)
    
    # queryset = Address.objects.all()
    # serializer_class = AddressSerializer
    # permission_classes = [permissions.IsAuthenticated]
    
    # def get_object(self, user_id):
    #     obj = super().get_object()
    #     Only allow owner to access/update address
    #     if obj.user and obj.user != self.request.user:
    #         raise PermissionDenied("Not allowed to access this address.")
    #     return obj

class UserAddressView(APIView):
    permission_classes = [permissions.IsAuthenticated, IsOwner]

    def get_object(self, pk, *args, **kwargs):
        try:
            return Address.objects.get(pk=pk)
        except Address.DoesNotExist:
            raise Http404
        
    def get(self, request, pk=None, *args, **kwargs):
        if pk:
            address = self.get_object(pk=pk)
            serializer = AddressSerializer(address)
            return Response(serializer.data)
        else:
            addresses = Address.objects.filter(user=request.user)
            serializer = AddressSerializer(addresses, many=True)
            return Response(serializer.data)
        
    def post(self, request, *args, **kwargs):
        serializer = AddressSerializer(data=request.data, context={"request":request}) 
        if serializer.is_valid():
            serializer.save(user=request.user) # tie to logged-in user 
            return Response(serializer.data, status=status.HTTP_201_CREATED) 
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    def put(self, request, pk, *args, **kwargs):
        address = self.get_object(pk=pk)
        serializer = AddressSerializer(address, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK) 
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    def patch(self, request, pk, *args, **kwargs):
        address = self.get_object(pk=pk)
        serializer = AddressSerializer(address, data=request.data) 
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK) 
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    def delete(self, request, pk, *args, **kwargs):
        # Only allow deleting addresses belonging to the logged-in user
        address = self.get_object(pk=pk)
        address.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
    