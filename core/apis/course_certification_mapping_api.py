from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from mapping.models import CourseCertificationMapping
from core.serializers.mapping_serializer import CourseCertificationMappingSerializer


class CourseCertificationMappingAPI(APIView):

    def get(self, request):

        mappings = CourseCertificationMapping.objects.all()
        serializer = CourseCertificationMappingSerializer(mappings, many=True)

        return Response(serializer.data)


    def post(self, request):

        serializer = CourseCertificationMappingSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)