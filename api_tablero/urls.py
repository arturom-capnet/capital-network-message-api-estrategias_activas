from django.urls import path
from rest_framework.urlpatterns import format_suffix_patterns

from api_tablero.models import VUsuarios
from .viewsets import *


# API endpoints
urlpatterns = format_suffix_patterns([
    path('tablero/tracker/', VTrackerViewSet.as_view()),
    path('tablero/info/', VInformacionViewSet.as_view()),
    path('tablero/usuarios/', VUsuariosViewSet.as_view()),
    path('tablero/usuarios/login/', UsuariosLoginViewSet.as_view()),
    path('tablero/tecnicos/', VTecnicosViewSet.as_view()),
    path('tablero/ordenes_activas/', OrdenesActivasViewSet.as_view()),
    path('tablero/lista_asesores/', ListaAsesoresViewSet.as_view()),
    path('tablero/info_citas/', VInformacionCitasViewSet.as_view()),
    path('tablero/info_crm/<str:vin>/', VInformacionCrmViewSet.as_view())
])
