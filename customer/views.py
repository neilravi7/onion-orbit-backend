from django.http import Http404
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Customer
from .serializers import CustomerSerializers


class CustomerAPIView(APIView):
    def get_object(self, user_id):
        try:
            return Customer.objects.get(user__id=user_id)
        except Customer.DoesNotExist:
            raise Http404
        
        
    def get(self, request, user_id):
        customer = self.get_object(user_id)
        serializer = CustomerSerializers(customer)
        return Response(serializer.data)
    
    def put(self, request, user_id):
        customer = self.get_object(user_id)
        serializer = CustomerSerializers(customer, data=request.data)
        if serializer.is_valid():
            serializer.save()
        return Response(serializer.data)
        

