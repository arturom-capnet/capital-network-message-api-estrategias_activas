from django.db import models


class VEstrategias(models.Model):
    id = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=150, blank=True, null=True)
    comentarios = models.CharField(max_length=200, blank=True, null=True)
    fecha_hora_creacion = models.DateTimeField()
    fecha_inicial = models.DateField(blank=True, null=True)
    fecha_final = models.DateField(blank=True, null=True)
    usuario_asignado = models.IntegerField(blank=True, null=True)
    tipo = models.CharField(max_length=1, blank=True, null=True)
    estado = models.IntegerField()
    usuario_creador = models.IntegerField(blank=True, null=True)
    filtros = models.TextField(blank=True, null=True)

    class Meta:
        managed = False  # Created from a view. Don't remove.
        db_table = "v_estrategias"


class Estrategias(models.Model):
    id = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=150, blank=True, null=True)
    comentarios = models.CharField(max_length=200, blank=True, null=True)
    fecha_hora_creacion = models.DateTimeField()
    fecha_inicial = models.DateField(blank=True, null=True)
    fecha_final = models.DateField(blank=True, null=True)
    usuario_asignado = models.IntegerField(blank=True, null=True)
    tipo = models.CharField(max_length=1, blank=True, null=True)
    estado = models.IntegerField()
    usuario_creador = models.IntegerField(blank=True, null=True)
    filtros = models.TextField(blank=True, null=True)

    class Meta:
        managed = True
        db_table = "estrategias"

    def __str__(self):
        return self.nombre


class PlantillaMensaje(models.Model):
    id = models.BigAutoField(primary_key=True)
    descripcion = models.CharField(max_length=150, null=True, blank=True)
    mensaje = models.CharField(max_length=500, null=True, blank=True)
    imagen = models.CharField(max_length=500, null=True, blank=True)
    activo = models.BooleanField(default=True)

    class Meta:
        managed = True
        db_table = "plantilla_mensaje"

    def __str__(self) -> str:
        return self.descripcion


class MensajePorEstrategia(models.Model):
    id = models.BigAutoField(primary_key=True)
    mensaje = models.ForeignKey(PlantillaMensaje, null=True, on_delete=models.SET_NULL)
    estrategia = models.ForeignKey(Estrategias, null=True, on_delete=models.SET_NULL)

    class Meta:
        managed = True
        db_table = "mensajes_estrategias"


class LogEnvioEstrategiaWhatsApp(models.Model):
    id = models.BigAutoField(primary_key=True)
    id_estrategia = models.IntegerField(blank=True, null=True)
    vin = models.CharField(max_length=100, null=True)
    telefono = models.CharField(max_length=20, null=True, blank=True)
    error = models.BooleanField()
    motivo = models.CharField(max_length=100, null=True, blank=True)
    fecha_hora_envio = models.DateTimeField(auto_now_add=True, null=True, blank=True)
    tipo = models.CharField(max_length=100, null=True, blank=True)

    class Meta:
        managed = True
        db_table = "log_envio_estrategias_whatsapp"


class VEnvioAutomatico(models.Model):
    id = models.BigIntegerField(primary_key=True)
    vin = models.CharField(max_length=20)
    fecha_propuesta = models.DateField(blank=True, null=True)
    id_estrategia = models.IntegerField()
    nombre = models.CharField(max_length=150, blank=True, null=True)
    estado = models.IntegerField()
    tipo = models.CharField(max_length=1, blank=True, null=True)
    criterio_7_14_21 = models.IntegerField(blank=True, null=True)
    telefono = models.CharField(max_length=10)
    modelo = models.CharField(max_length=100, blank=True, null=True)
    placa = models.CharField(max_length=10, blank=True, null=True)
    celular = models.CharField(max_length=50, blank=True, null=True)
    nombre_cliente = models.CharField(max_length=150, blank=True, null=True)
    email = models.CharField(max_length=150, blank=True, null=True)
    mensaje = models.IntegerField()

    class Meta:
        managed = False  # Created from a view. Don't remove.
        db_table = "v_envio_automatico"
