from rest_framework.views import APIView
from rest_framework.status import *
from rest_framework.response import Response
from rest_framework.parsers import JSONParser
from .models import LogEnvioEstrategiaWhatsApp
from .whatsapp import WhatsApp


class MensajeNoShowView(APIView):
    parser_class = JSONParser

    def post(self, request):
        data = request.data
        print(data)
        mensaje = WhatsApp()
        mensaje.envia_mensaje(52, data.phone, data.body , None)

        log = LogEnvioEstrategiaWhatsApp(
            id_estrategia=None if not  data.id_estrategia  else data.id_estrategia,
            vin=data.vin,
            telefono=data.telefono,
            error=False,
            motivo="Enviado",
            tipo="No Show"
            )
        log.save() 
        return Response(data={"status":"ok"}, status=HTTP_200_OK)


class MensajeRecordatorioView(APIView):
    parser_class = JSONParser

    def post(self, request):
        data = request.data
        print(data)
        mensaje = WhatsApp()
        mensaje.envia_mensaje(52, data.phone, data.body , None)

        log = LogEnvioEstrategiaWhatsApp(
            id_estrategia=None if not  data.id_estrategia  else data.id_estrategia,
            vin=data.vin,
            telefono=data.telefono,
            error=False,
            motivo="Enviado",
            tipo="Recordatorio"
            )
        log.save() 
        return Response(data={"status":"ok"}, status=HTTP_200_OK)