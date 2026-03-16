from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from vendor.models import Vendor
from core.serializers.vendor_serializer import VendorSerializer


class VendorAPI(APIView):

    def get(self, request):

        vendors = Vendor.objects.all()
        serializer = VendorSerializer(vendors, many=True)

        return Response(serializer.data)


    def post(self, request):

        serializer = VendorSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)