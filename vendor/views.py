from .models import Vendor
from rest_framework.views import APIView
from django.http import Http404
from rest_framework.response import Response
from .serializers import VendorSerializer

class VendorAPIView(APIView):
    def get_object(self, user_id):
        try:
            return Vendor.objects.get(user__id=user_id)
        except Vendor.DoesNotExist:
            raise Http404
    
    def get(self, request, user_id=None):
        if user_id:
            vendor = self.get_object(user_id)
            serializer = VendorSerializer(vendor)
            return Response(serializer.data)
        else:
            vendors = Vendor.objects.all()
            serializer = VendorSerializer(vendors, many=True)
            return Response(serializer.data)
    
    def put(self, request, user_id):
        vendor = self.get_object(user_id)
        serializer = VendorSerializer(vendor, data=request.data)
        if serializer.is_valid():
            serializer.save()
        return Response(serializer.data)
    
    def patch(self, request, user_id):
        vendor = self.get_object(user_id)
        serializer = VendorSerializer(vendor, data=request.data)
        if serializer.is_valid():
            serializer.save()
        return Response(serializer.data)
