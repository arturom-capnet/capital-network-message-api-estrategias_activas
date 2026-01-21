from django.conf import settings
from rest_framework import viewsets, status
from rest_framework.decorators import api_view
from django.views.decorators.csrf import csrf_exempt
from rest_framework.response import Response
import requests as rq

from rest_framework.renderers import JSONRenderer

token = settings.TOKEN_WHATSAPP
instancia = settings.ID_INSTANCIA_WHATSAPP
uri_base = settings.URL_CHAT_API

@csrf_exempt
@api_view(['post'])
def envia_mensaje(request):

    if request.method == 'POST':

        print(request.data)        
        url_send_msg = f'{uri_base}/instance{instancia}/sendMessage?token={token}'
        data = {"phone":request.data['phone'], "body": request.data['body']}
        send_msg = rq.post(url_send_msg, data=data, timeout=10)
        print(send_msg.text)
    
        if send_msg.status_code == 200:
          
          response = Response(
            {"detail": "Mensaje enviado",
              "success": "true"},
              content_type="application/json",
              status=status.HTTP_200_OK,
            )
          response.accepted_renderer = JSONRenderer()
          response.accepted_media_type = "application/json"
          response.renderer_context = {}
          return response

        elif send_msg.status_code > 400:

          response = Response(
            {"detail": "Error",
              "success": "false"},
              content_type="application/json",
              status=status.HTTP_400_BAD_REQUEST,
            )
          response.accepted_renderer = JSONRenderer()
          response.accepted_media_type = "application/json"
          response.renderer_context = {}
          return response


@api_view(['post', 'get'])
def envia_mensaje_archivo(request):

  if request.method == 'POST':

    url_send_msg = f'{uri_base}/instance{instancia}/sendFile?token={token}'

    data = {"phone":request.data["phone"], 
            "body": request.data["archivo"],
            "filename":request.data["nombre_archivo"],
            "caption":request.data["body"]}
    send_msg = rq.post(url_send_msg, data=data)
    print(send_msg.text)
  
    if send_msg.status_code == 200:
      
      response = Response(
        {"detail": "Mensaje enviado",
          "success": True,
          "existe":True,
          "enviado":True},
          content_type="application/json",
          status=status.HTTP_200_OK,
        )
      response.accepted_renderer = JSONRenderer()
      response.accepted_media_type = "application/json"
      response.renderer_context = {}
      return response

    elif send_msg.status_code > 400:

      response = Response(
        {"detail": "Error",
          "success": "false",
          "enviado":False},
          content_type="application/json",
          status=status.HTTP_400_BAD_REQUEST,
        )
      response.accepted_renderer = JSONRenderer()
      response.accepted_media_type = "application/json"
      response.renderer_context = {}
      return response

  elif request.method == 'GET':
      return Response("OK")


