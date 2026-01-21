from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.request import Request
from rest_framework import status
from django.conf import settings
from .models import Mensaje, MensajeEstado


class WebHookAPI(APIView):

    def post(self, request):
        data = request.data
        if data.get("messages"):

            mensaje = Mensaje(
                id = data["messages"][0]["id"],
                saliente = data["messages"][0]["self"], 
                mensaje = data["messages"][0]["body"], 
                autor = data["messages"][0]["author"][:-5], 
                autor_nombre = data["messages"][0]["senderName"],
                chat_id = data["messages"][0]["chatId"],
                tipo = data["messages"][0]["type"],
                tiempo = data["messages"][0]["time"]
                )
            mensaje.save()
            print(data)

        elif data.get("ack"):
            
            mensaje_estado = MensajeEstado(
                mensaje_id = data["ack"][0]["id"],
                chat_id = data["ack"][0]["chatId"],
                estado = data["ack"][0]["status"]
            )
            mensaje_estado.save()
            print(data)
        return Response({"status":"ok"}, status=status.HTTP_200_OK)