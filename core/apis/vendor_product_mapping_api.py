from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from mapping.models import VendorProductMapping
from core.serializers.mapping_serializer import VendorProductMappingSerializer


class VendorProductMappingAPI(APIView):

    def get(self, request):

        mappings = VendorProductMapping.objects.all()
        serializer = VendorProductMappingSerializer(mappings, many=True)

        return Response(serializer.data)


    def post(self, request):

        serializer = VendorProductMappingSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)