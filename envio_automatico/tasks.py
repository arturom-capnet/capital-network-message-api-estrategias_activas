from django.conf import settings
from django.forms.models import model_to_dict
from .models import PlantillaMensaje, VEnvioAutomatico, LogEnvioEstrategiaWhatsApp
from .whatsapp import WhatsApp


def tarea_mensajes_whatsapp():
    envios = VEnvioAutomatico.objects.all()
    plantillas_mensajes = PlantillaMensaje.objects.all()

    for envio in envios.iterator():
        if plantillas_mensajes.filter(pk=envio.mensaje).exists():
            plantilla_mensaje = plantillas_mensajes.get(pk=envio.mensaje)
            mensaje_formateado = plantilla_mensaje.mensaje.replace(r"\n", "\n").format(**model_to_dict(envio))            
            
            imagen_url = None if not plantilla_mensaje.imagen else plantilla_mensaje

            mensaje_whatsapp = WhatsApp()
            try:
                mensaje_whatsapp.envia_mensaje("52", envio.telefono, mensaje_formateado, imagen_url=imagen_url)
                log = LogEnvioEstrategiaWhatsApp(
                    id_estrategia=envio.id_estrategia,
                    vin = envio.vin,
                    telefono=envio.telefono,
                    error = False,
                    motivo = "Enviado",
                    tipo="Crm"
                )
                log.save()
            
            except Exception as e :
                print("Error", e)

            print(envio.id_estrategia, envio.nombre_cliente, imagen_url)
