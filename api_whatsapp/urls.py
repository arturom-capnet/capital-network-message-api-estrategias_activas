from django.urls import path
from rest_framework.urlpatterns import format_suffix_patterns
from .viewsets import envia_mensaje
from api_whatsapp import viewsets

# API endpoints
urlpatterns = format_suffix_patterns([
    path('wa/msj/', viewsets.envia_mensaje, name='msj'),   
    path('wa/msj_file/', viewsets.envia_mensaje_archivo, name='msj_file'),
])