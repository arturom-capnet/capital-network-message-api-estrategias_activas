from django.urls import path
from rest_framework.urlpatterns import format_suffix_patterns
from .views import MensajeNoShowView, MensajeRecordatorioView

# API endpoints
urlpatterns = format_suffix_patterns([
    path('wa/msj/noshow/', MensajeNoShowView.as_view(), name='msj_noshow'),
    path('wa/msj/recordatorio/', MensajeRecordatorioView.as_view(), name="msj_recordatorio" )
])