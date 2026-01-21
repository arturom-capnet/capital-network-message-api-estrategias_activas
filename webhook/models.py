from django.db import models

# Create your models here.

class Mensaje(models.Model):

    id = models.CharField(primary_key=True, max_length=100)
    saliente = models.BooleanField()
    mensaje = models.CharField(max_length=500, null=True, blank=True)
    autor = models.CharField(max_length=100, null=True, blank=True)
    autor_nombre = models.CharField(max_length=100, null=True, blank=True)
    chat_id = models.CharField(max_length=100, null=True, blank=True)
    tipo = models.CharField(max_length=100, null=True, blank=True)
    tiempo = models.CharField(max_length=100, null=True, blank=True)
    fecha_hora_registro = models.DateTimeField(auto_now_add=True)

    class Meta:
        managed = True
        db_table = "mensajes"


class MensajeEstado(models.Model):

    id = models.BigAutoField(primary_key=True)
    mensaje = models.ForeignKey(Mensaje, on_delete=models.SET_NULL, null=True)
    chat_id = models.CharField(max_length=100, null=True, blank=True)
    estado = models.CharField(max_length=25, null=True, blank=True)
    fecha_hora_registro = models.DateTimeField(auto_now_add=True)

    class Meta:
        managed = True
        db_table = "estado_mensajes"
