from django.contrib import admin

from .models import *


@admin.register(Estrategias)
class EstrategiasAdmin(admin.ModelAdmin):
    pass


@admin.register(PlantillaMensaje)
class PlantillaMensajeAdmin(admin.ModelAdmin):

    list_display = ("descripcion", "mensaje", "imagen", "activo")


@admin.register(MensajePorEstrategia)
class MensajePorEstrategiaAdmin(admin.ModelAdmin):
    pass


@admin.register(LogEnvioEstrategiaWhatsApp)
class LogEnvioEstrategiaWhatsAppAdmin(admin.ModelAdmin):
    pass
