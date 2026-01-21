from .models import EstrategiasActivasByD,EstrategiasActivasBonaparte,EstrategiasActivasFord, EstrategiasActivasMazda, EstrategiasActivasMercedesBenz, EstrategiasActivasMotorysaMitsubishi, EstrategiasActivasRenault, EstrategiasActivasVolkswagen
from .serializers import EstrategiasActivasByDSerializer, EstrategiasActivasBonaparteSerializer, EstrategiasActivasFordSerializer, EstrategiasActivasMazdaSerializer, EstrategiasActivasMercedesBenzSerializer, EstrategiasActivasMotorysaMitsubishiSerializer, EstrategiasActivasRenaultSerializer, EstrategiasActivasVolkswagenSerializer
from rest_framework.views import APIView
from rest_framework.status import *
from rest_framework.response import Response


class EstrategiasActivasFordView(APIView):
    serializer_class = EstrategiasActivasFordSerializer

    def get(self, request):
        query_citas = EstrategiasActivasFord.objects.all()
        serializer = self.serializer_class(query_citas, many = True)
        return Response(serializer.data, status = HTTP_200_OK)


class EstrategiasActivasMazdaView(APIView):
    serializer_class = EstrategiasActivasMazdaSerializer

    def get(self, request):
        query_citas = EstrategiasActivasMazda.objects.all()
        serializer = self.serializer_class(query_citas, many = True)
        return Response(serializer.data, status = HTTP_200_OK)


class EstrategiasActivasMercedesBenzView(APIView):
    serializer_class = EstrategiasActivasMercedesBenzSerializer

    def get(self, request):
        query_citas = EstrategiasActivasMercedesBenz.objects.all()
        serializer = self.serializer_class(query_citas, many = True)
        return Response(serializer.data, status = HTTP_200_OK)


class EstrategiasActivasMotorysaMitsubishiView(APIView):
    serializer_class = EstrategiasActivasMotorysaMitsubishiSerializer

    def get(self, request):
        query_citas = EstrategiasActivasMotorysaMitsubishi.objects.all()
        serializer = self.serializer_class(query_citas, many = True)
        return Response(serializer.data, status = HTTP_200_OK)


class EstrategiasActivasRenaultView(APIView):
    serializer_class = EstrategiasActivasRenaultSerializer

    def get(self, request):
        query_citas = EstrategiasActivasRenault.objects.all()
        serializer = self.serializer_class(query_citas, many = True)
        return Response(serializer.data, status = HTTP_200_OK)


class EstrategiasActivasVolkswagenView(APIView):
    serializer_class = EstrategiasActivasVolkswagenSerializer

    def get(self, request):
        query_citas = EstrategiasActivasVolkswagen.objects.all()
        serializer = self.serializer_class(query_citas, many = True)
        return Response(serializer.data, status = HTTP_200_OK)
    
class EstrategiasActivasBonaparteView(APIView):
    serializer_class = EstrategiasActivasBonaparteSerializer

    def get(self, request):
        query_citas = EstrategiasActivasBonaparte.objects.all()
        serializer = self.serializer_class(query_citas, many = True)
        return Response(serializer.data, status = HTTP_200_OK)
    
class EstrategiasActivasByDView(APIView):
    serializer_class = EstrategiasActivasByDSerializer

    def get(self, request):
        query_citas = EstrategiasActivasByD.objects.all()
        serializer = self.serializer_class(query_citas, many = True)
        return Response(serializer.data, status = HTTP_200_OK)
