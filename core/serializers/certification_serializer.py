from rest_framework import serializers
from certification.models import Certification


class CertificationSerializer(serializers.ModelSerializer):

    class Meta:
        model = Certification
        fields = "__all__"