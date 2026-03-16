from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from certification.models import Certification
from core.serializers.certification_serializer import CertificationSerializer


class CertificationAPI(APIView):

    def get(self, request):

        certifications = Certification.objects.all()
        serializer = CertificationSerializer(certifications, many=True)

        return Response(serializer.data)


    def post(self, request):

        serializer = CertificationSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)