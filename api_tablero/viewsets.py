from http.client import HTTP_PORT
from urllib import request
from rest_framework import viewsets
from rest_framework.views import APIView
from rest_framework.status import *
from rest_framework.response import Response
from rest_framework.request import Request
from .serializers import VInformacionCitasSerializer, VInformacionCrmSerializer, VOperacionesTecnicoSerializer, VTrackerSerializer, VInformacionSerializer, VUsuariosSerializer, VTecnicosSerializer
from .models import VInformacionCitas, VInformacionCrm, VOperacionesTecnico, VTracker, VInformacion, VUsuarios, VTecnicos


## Clase para obtener los chips correspondientes a un Tracker
class VTrackerViewSet(APIView):

    serializer_class = VTrackerSerializer
    lookup_field = 'no_orden'

    def post(self, request):

        if request.data.get("no_orden"):

            no_orden = request.data["no_orden"]
            query = VTracker.objects.filter(no_orden = no_orden).order_by("-fin_tecnico")
            serializer = self.serializer_class(query, many=True)
            if query.count() > 1:
                return Response(serializer.data, status=HTTP_200_OK)
            
            else:
                return Response({"details":"Trackers no encontrados"}, status = HTTP_404_NOT_FOUND)

        elif not request.data.get("no_orden"):
            return Response({"details":"Parámetros no válidos"}, status=HTTP_400_BAD_REQUEST)


class VInformacionViewSet (APIView):
    serializer_class = VInformacionSerializer
    lookup_field = 'no_orden'

    def post(self, request):
        no_orden = request.data.get("no_orden")
        id_hd = request.data.get("id_hd")
        if no_orden or id_hd:
            if no_orden: 
                print("Orden encontrada")
                try:
                    query_orden = VInformacion.objects.filter(no_orden=no_orden).first()
                except Exception:
                    return Response({"details":"Registro no encontrado"})
                
                serializer = self.serializer_class(query_orden)
                return Response(serializer.data, status=HTTP_200_OK)

            elif id_hd:
                print("id_hd encontrado")
                try:
                    query_id_hd = VInformacion.objects.get(id_hd=id_hd)
                except Exception:
                    return Response({"details":"Registro no encontrado"})

                serializer = self.serializer_class(query_id_hd)
                return Response(serializer.data, status=HTTP_200_OK)

        elif not no_orden or id_hd:
            return Response({"details": "Parámetros no válidos"}, status=HTTP_400_BAD_REQUEST)


class VUsuariosViewSet(APIView):
    serializer_class = VUsuariosSerializer
    
    def get(self, request):
        query = VUsuarios.objects.all()
        serializer = self.serializer_class(query, many=True)
        return Response(serializer.data, status=HTTP_200_OK)
    
    def post (self, request):

        if request.data.get("id_asesor"):
            id_asesor = request.data["id_asesor"]
            try: 
                query =  VUsuarios.objects.get(cveasesor=id_asesor)
            except Exception:
                return Response({"details":"Asesor no encontrado"}, status= HTTP_404_NOT_FOUND)
            
            serializer = self.serializer_class(query)
            return Response(serializer.data, status= HTTP_200_OK)

        elif request.data.get("cveusuario"):
            cve_usuario = request.data.get("cveusuario")

            try:
                query = VUsuarios.objects.filter(cveusuario=cve_usuario).first()

            except Exception:
                return Response({"details":"Usuario no encontrado"}, status = HTTP_404_NOT_FOUND)

            serializer = self.serializer_class(query)
            return Response(serializer.data, status=HTTP_200_OK)
        elif not request.data.get("id_asesor"):
            return Response ({"details":"Parámetro no válido"}, status=HTTP_400_BAD_REQUEST)


class UsuariosLoginViewSet(APIView):
    serializer_class = VUsuariosSerializer

    def post(self, request):

        if request.data.get("cveusuario") and request.data.get("pass_field"):
            usuario = request.data["cveusuario"]
            password = request.data["pass_field"]
            try:
                query = VUsuarios.objects.get(cveusuario=usuario, pass_field=password)
            except Exception:
                return Response({"details":"Usuario no encontrado"}, status=HTTP_404_NOT_FOUND)
            
            serializer = self.serializer_class(query)
            return Response(serializer.data, status= HTTP_200_OK)

        elif not request.data.get("cveusuario") and not request.data.get("pass_field"):
            return Response({"details":"Parámetros no válidos"}, status=HTTP_400_BAD_REQUEST)


class VTecnicosViewSet(APIView):
    serializer_class = VTecnicosSerializer

    def post (self, request):
        
        if request.data.get("id_tecnico"):
            id_tecnico = request.data["id_tecnico"]

            try: 
                query = VTecnicos.objects.get(id_empleado=id_tecnico)
            except Exception:
                return Response ({"details":"Tecnico no encontrado"}, status=HTTP_404_NOT_FOUND)

            serializer = self.serializer_class(query)
            return Response(serializer.data, status = HTTP_200_OK)
            
        elif not request.data.get("id_tecnico"):
            return Response({"details":"Parámetro no válido"}, status=HTTP_400_BAD_REQUEST)

    def get (self, request):

        query = VTecnicos.objects.all()
        serializer = self.serializer_class(query, many=True)
        return Response(serializer.data, status= HTTP_200_OK)


class OrdenesActivasViewSet(APIView):

    def get(self, request):
        query = VOperacionesTecnico.objects.all().values_list("no_orden", flat=True).exclude(no_orden="0")
        
        return Response(query, status=HTTP_200_OK)


class ListaAsesoresViewSet(APIView):
    serializer_class = VUsuariosSerializer
    
    def get(self, request):
        query = VUsuarios.objects.filter(cveasesor__gt=0)
        serializer = self.serializer_class(query, many=True)
        return Response(serializer.data, status=HTTP_200_OK)


class VInformacionCitasViewSet(APIView):
    serializer_class = VInformacionCitasSerializer

    def post(self, request):
        

        if request.data.get("id_hd"):
            try:
                id_hd = request.data.get("id_hd")
                query = VInformacionCitas.objects.get(id_hd=id_hd)

            except Exception: 
                return Response({"details":"Registro no encontrado"}, status=HTTP_404_NOT_FOUND)

            serializer = self.serializer_class(query)
            return Response(serializer.data, status=HTTP_200_OK)

        elif request.data.get("no_cita"):
            try: 
                no_cita = request.data.get("no_cita")
                query = VInformacionCitas.objects.get(no_cita=no_cita)

            except Exception:
                return Response ({"details":"Registro no encontrado"}, status=HTTP_404_NOT_FOUND)

            serializer = self.serializer_class(query)
            return Response(serializer.data, status=HTTP_200_OK)

        elif not request.data.get("id_hd") or not request.data.get("no_cita"):
            return Response({"details":"Parámetros no válidos"}, status=HTTP_400_BAD_REQUEST)



class VInformacionCrmViewSet(APIView):

    serializer_class = VInformacionCrmSerializer

    def get(self, request, vin):

        query = VInformacionCrm.objects.filter(vin=vin).order_by("-fecha_orden").first()
        serializer = self.serializer_class(query, many=False)
        return Response(serializer.data, status=HTTP_200_OK)