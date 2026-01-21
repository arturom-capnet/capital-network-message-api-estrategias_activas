from django.db import models

# Create your models here.
class EstrategiasActivasFord(models.Model):
    id = models.BigIntegerField(primary_key=True)
    fecha = models.DateField(blank=True, null=True)
    year_estrategia = models.IntegerField(blank=True, null=True)
    mes_estrategia = models.CharField(db_column='mes_Estrategia', max_length=2, db_collation='Modern_Spanish_CI_AS', blank=True, null=True)  # Field name made lowercase.
    tipo_estrategia = models.CharField(max_length=100, db_collation='Modern_Spanish_CI_AS')
    estrategia = models.CharField(max_length=150, db_collation='Modern_Spanish_CI_AS', blank=True, null=True)
    estado = models.CharField(max_length=8, db_collation='Modern_Spanish_CI_AS')
    vin = models.CharField(max_length=20, db_collation='Modern_Spanish_CI_AS')
    placas = models.CharField(max_length=10, db_collation='Modern_Spanish_CI_AS', blank=True, null=True)
    id_estrategia = models.IntegerField()
    fecha_hora = models.DateTimeField(blank=True, null=True)
    contactado = models.IntegerField()
    nocontactado = models.IntegerField()
    total = models.IntegerField()
    status_citas = models.CharField(db_column='Status_Citas', max_length=150, db_collation='Modern_Spanish_CI_AS')  # Field name made lowercase.
    sub_tipificacion = models.CharField(db_column='Sub_tipificacion', max_length=150, db_collation='Modern_Spanish_CI_AS', blank=True, null=True)  # Field name made lowercase.
    tipo_contacto = models.CharField(db_column='[Tipo Contacto]', max_length=150, db_collation='Modern_Spanish_CI_AS')  # Field name made lowercase.
    efectivo = models.CharField(db_column='Efectivo', max_length=150, db_collation='Modern_Spanish_CI_AS')  # Field name made lowercase.
    usuarioasignado = models.CharField(max_length=50, db_collation='Modern_Spanish_CI_AS')
    visita = models.IntegerField()
    fecha_ini_orden_servicio = models.DateTimeField(db_column='FECHA_INI_ORDEN_SERVICIO', blank=True, null=True)  # Field name made lowercase.
    nombre_cliente = models.CharField(db_column='Nombre_Cliente', max_length=150, db_collation='Modern_Spanish_CI_AS', blank=True, null=True)  # Field name made lowercase.
    telefono = models.CharField(db_column='TELEFONO', max_length=50, db_collation='Modern_Spanish_CI_AS', blank=True, null=True)  # Field name made lowercase.
    celular = models.CharField(max_length=50, db_collation='Modern_Spanish_CI_AS', blank=True, null=True)
    direccion = models.CharField(db_column='DIRECCION', max_length=150, db_collation='Modern_Spanish_CI_AS', blank=True, null=True)  # Field name made lowercase.
    modelo = models.CharField(max_length=100, db_collation='Modern_Spanish_CI_AS', blank=True, null=True)
    year_modelo = models.IntegerField(blank=True, null=True)
    correo = models.CharField(max_length=150, db_collation='Modern_Spanish_CI_AS', blank=True, null=True)
    observaciones = models.CharField(max_length=500, db_collation='Modern_Spanish_CI_AS', blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'estrategias_activas_ford'


class EstrategiasActivasMazda(models.Model):
    id = models.BigIntegerField(primary_key=True)
    fecha = models.DateField(blank=True, null=True)
    year_estrategia = models.IntegerField(blank=True, null=True)
    mes_estrategia = models.CharField(db_column='mes_Estrategia', max_length=2, db_collation='Modern_Spanish_CI_AS', blank=True, null=True)  # Field name made lowercase.
    tipo_estrategia = models.CharField(max_length=100, db_collation='Modern_Spanish_CI_AS')
    estrategia = models.CharField(max_length=150, db_collation='Modern_Spanish_CI_AS', blank=True, null=True)
    estado = models.CharField(max_length=8, db_collation='Modern_Spanish_CI_AS')
    vin = models.CharField(max_length=20, db_collation='Modern_Spanish_CI_AS')
    placas = models.CharField(max_length=10, db_collation='Modern_Spanish_CI_AS', blank=True, null=True)
    id_estrategia = models.IntegerField()
    fecha_hora = models.DateTimeField(blank=True, null=True)
    contactado = models.IntegerField()
    nocontactado = models.IntegerField()
    total = models.IntegerField()
    status_citas = models.CharField(db_column='Status_Citas', max_length=150, db_collation='Modern_Spanish_CI_AS')  # Field name made lowercase.
    sub_tipificacion = models.CharField(db_column='Sub_tipificacion', max_length=150, db_collation='Modern_Spanish_CI_AS', blank=True, null=True)  # Field name made lowercase.
    tipo_contacto = models.CharField(db_column='[Tipo Contacto]', max_length=150, db_collation='Modern_Spanish_CI_AS')  # Field name made lowercase.
    efectivo = models.CharField(db_column='Efectivo', max_length=150, db_collation='Modern_Spanish_CI_AS')  # Field name made lowercase.
    usuarioasignado = models.CharField(max_length=50, db_collation='Modern_Spanish_CI_AS')
    visita = models.IntegerField()
    fecha_ini_orden_servicio = models.DateTimeField(db_column='FECHA_INI_ORDEN_SERVICIO', blank=True, null=True)  # Field name made lowercase.
    nombre_cliente = models.CharField(db_column='Nombre_Cliente', max_length=150, db_collation='Modern_Spanish_CI_AS', blank=True, null=True)  # Field name made lowercase.
    telefono = models.CharField(db_column='TELEFONO', max_length=50, db_collation='Modern_Spanish_CI_AS', blank=True, null=True)  # Field name made lowercase.
    celular = models.CharField(max_length=50, db_collation='Modern_Spanish_CI_AS', blank=True, null=True)
    direccion = models.CharField(db_column='DIRECCION', max_length=150, db_collation='Modern_Spanish_CI_AS', blank=True, null=True)  # Field name made lowercase.
    modelo = models.CharField(max_length=100, db_collation='Modern_Spanish_CI_AS', blank=True, null=True)
    year_modelo = models.IntegerField(blank=True, null=True)
    correo = models.CharField(max_length=150, db_collation='Modern_Spanish_CI_AS', blank=True, null=True)
    observaciones = models.CharField(max_length=500, db_collation='Modern_Spanish_CI_AS', blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'estrategias_activas_mazda'


class EstrategiasActivasMercedesBenz(models.Model):
    id = models.BigIntegerField(primary_key=True)
    fecha = models.DateField(blank=True, null=True)
    year_estrategia = models.IntegerField(blank=True, null=True)
    mes_estrategia = models.CharField(db_column='mes_Estrategia', max_length=2, db_collation='Modern_Spanish_CI_AS', blank=True, null=True)  # Field name made lowercase.
    tipo_estrategia = models.CharField(max_length=100, db_collation='Modern_Spanish_CI_AS')
    estrategia = models.CharField(max_length=150, db_collation='Modern_Spanish_CI_AS', blank=True, null=True)
    estado = models.CharField(max_length=8, db_collation='Modern_Spanish_CI_AS')
    vin = models.CharField(max_length=20, db_collation='Modern_Spanish_CI_AS')
    placas = models.CharField(max_length=10, db_collation='Modern_Spanish_CI_AS', blank=True, null=True)
    id_estrategia = models.IntegerField()
    fecha_hora = models.DateTimeField(blank=True, null=True)
    contactado = models.IntegerField()
    nocontactado = models.IntegerField()
    total = models.IntegerField()
    status_citas = models.CharField(db_column='Status_Citas', max_length=150, db_collation='Modern_Spanish_CI_AS')  # Field name made lowercase.
    sub_tipificacion = models.CharField(db_column='Sub_tipificacion', max_length=150, db_collation='Modern_Spanish_CI_AS', blank=True, null=True)  # Field name made lowercase.
    tipo_contacto = models.CharField(db_column='[Tipo Contacto]', max_length=150, db_collation='Modern_Spanish_CI_AS')  # Field name made lowercase.
    efectivo = models.CharField(db_column='Efectivo', max_length=150, db_collation='Modern_Spanish_CI_AS')  # Field name made lowercase.
    usuarioasignado = models.CharField(max_length=50, db_collation='Modern_Spanish_CI_AS')
    visita = models.IntegerField()
    fecha_ini_orden_servicio = models.DateTimeField(db_column='FECHA_INI_ORDEN_SERVICIO', blank=True, null=True)  # Field name made lowercase.
    nombre_cliente = models.CharField(db_column='Nombre_Cliente', max_length=150, db_collation='Modern_Spanish_CI_AS', blank=True, null=True)  # Field name made lowercase.
    telefono = models.CharField(db_column='TELEFONO', max_length=50, db_collation='Modern_Spanish_CI_AS', blank=True, null=True)  # Field name made lowercase.
    celular = models.CharField(max_length=50, db_collation='Modern_Spanish_CI_AS', blank=True, null=True)
    direccion = models.CharField(db_column='DIRECCION', max_length=150, db_collation='Modern_Spanish_CI_AS', blank=True, null=True)  # Field name made lowercase.
    modelo = models.CharField(max_length=100, db_collation='Modern_Spanish_CI_AS', blank=True, null=True)
    year_modelo = models.IntegerField(blank=True, null=True)
    correo = models.CharField(max_length=150, db_collation='Modern_Spanish_CI_AS', blank=True, null=True)
    observaciones = models.CharField(max_length=500, db_collation='Modern_Spanish_CI_AS', blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'estrategias_activas_mercedes_benz'


class EstrategiasActivasMotorysaMitsubishi(models.Model):
    id = models.BigIntegerField(primary_key=True)
    fecha = models.DateField(blank=True, null=True)
    year_estrategia = models.IntegerField(blank=True, null=True)
    mes_estrategia = models.CharField(db_column='mes_Estrategia', max_length=2, db_collation='Modern_Spanish_CI_AS', blank=True, null=True)  # Field name made lowercase.
    tipo_estrategia = models.CharField(max_length=100, db_collation='Modern_Spanish_CI_AS')
    estrategia = models.CharField(max_length=150, db_collation='Modern_Spanish_CI_AS', blank=True, null=True)
    estado = models.CharField(max_length=8, db_collation='Modern_Spanish_CI_AS')
    vin = models.CharField(max_length=20, db_collation='Modern_Spanish_CI_AS')
    placas = models.CharField(max_length=10, db_collation='Modern_Spanish_CI_AS', blank=True, null=True)
    id_estrategia = models.IntegerField()
    fecha_hora = models.DateTimeField(blank=True, null=True)
    contactado = models.IntegerField()
    nocontactado = models.IntegerField()
    total = models.IntegerField()
    status_citas = models.CharField(db_column='Status_Citas', max_length=150, db_collation='Modern_Spanish_CI_AS')  # Field name made lowercase.
    sub_tipificacion = models.CharField(db_column='Sub_tipificacion', max_length=150, db_collation='Modern_Spanish_CI_AS', blank=True, null=True)  # Field name made lowercase.
    tipo_contacto = models.CharField(db_column='[Tipo Contacto]', max_length=150, db_collation='Modern_Spanish_CI_AS')  # Field name made lowercase.
    efectivo = models.CharField(db_column='Efectivo', max_length=150, db_collation='Modern_Spanish_CI_AS')  # Field name made lowercase.
    usuarioasignado = models.CharField(max_length=50, db_collation='Modern_Spanish_CI_AS')
    visita = models.IntegerField()
    fecha_ini_orden_servicio = models.DateTimeField(db_column='FECHA_INI_ORDEN_SERVICIO', blank=True, null=True)  # Field name made lowercase.
    nombre_cliente = models.CharField(db_column='Nombre_Cliente', max_length=150, db_collation='Modern_Spanish_CI_AS', blank=True, null=True)  # Field name made lowercase.
    telefono = models.CharField(db_column='TELEFONO', max_length=50, db_collation='Modern_Spanish_CI_AS', blank=True, null=True)  # Field name made lowercase.
    celular = models.CharField(max_length=50, db_collation='Modern_Spanish_CI_AS', blank=True, null=True)
    direccion = models.CharField(db_column='DIRECCION', max_length=150, db_collation='Modern_Spanish_CI_AS', blank=True, null=True)  # Field name made lowercase.
    modelo = models.CharField(max_length=100, db_collation='Modern_Spanish_CI_AS', blank=True, null=True)
    year_modelo = models.IntegerField(blank=True, null=True)
    correo = models.CharField(max_length=150, db_collation='Modern_Spanish_CI_AS', blank=True, null=True)
    observaciones = models.CharField(max_length=500, db_collation='Modern_Spanish_CI_AS', blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'estrategias_activas_motorysa_mitsubishi'


class EstrategiasActivasRenault(models.Model):
    id = models.BigIntegerField(primary_key=True)
    fecha = models.DateField(blank=True, null=True)
    year_estrategia = models.IntegerField(blank=True, null=True)
    mes_estrategia = models.CharField(db_column='mes_Estrategia', max_length=2, db_collation='Modern_Spanish_CI_AS', blank=True, null=True)  # Field name made lowercase.
    tipo_estrategia = models.CharField(max_length=100, db_collation='Modern_Spanish_CI_AS')
    estrategia = models.CharField(max_length=150, db_collation='Modern_Spanish_CI_AS', blank=True, null=True)
    estado = models.CharField(max_length=8, db_collation='Modern_Spanish_CI_AS')
    vin = models.CharField(max_length=20, db_collation='Modern_Spanish_CI_AS')
    placas = models.CharField(max_length=10, db_collation='Modern_Spanish_CI_AS', blank=True, null=True)
    id_estrategia = models.IntegerField()
    fecha_hora = models.DateTimeField(blank=True, null=True)
    contactado = models.IntegerField()
    nocontactado = models.IntegerField()
    total = models.IntegerField()
    status_citas = models.CharField(db_column='Status_Citas', max_length=150, db_collation='Modern_Spanish_CI_AS')  # Field name made lowercase.
    sub_tipificacion = models.CharField(db_column='Sub_tipificacion', max_length=150, db_collation='Modern_Spanish_CI_AS', blank=True, null=True)  # Field name made lowercase.
    tipo_contacto = models.CharField(db_column='[Tipo Contacto]', max_length=150, db_collation='Modern_Spanish_CI_AS')  # Field name made lowercase.
    efectivo = models.CharField(db_column='Efectivo', max_length=150, db_collation='Modern_Spanish_CI_AS')  # Field name made lowercase.
    usuarioasignado = models.CharField(max_length=50, db_collation='Modern_Spanish_CI_AS')
    visita = models.IntegerField()
    fecha_ini_orden_servicio = models.DateTimeField(db_column='FECHA_INI_ORDEN_SERVICIO', blank=True, null=True)  # Field name made lowercase.
    nombre_cliente = models.CharField(db_column='Nombre_Cliente', max_length=150, db_collation='Modern_Spanish_CI_AS', blank=True, null=True)  # Field name made lowercase.
    telefono = models.CharField(db_column='TELEFONO', max_length=50, db_collation='Modern_Spanish_CI_AS', blank=True, null=True)  # Field name made lowercase.
    celular = models.CharField(max_length=50, db_collation='Modern_Spanish_CI_AS', blank=True, null=True)
    direccion = models.CharField(db_column='DIRECCION', max_length=150, db_collation='Modern_Spanish_CI_AS', blank=True, null=True)  # Field name made lowercase.
    modelo = models.CharField(max_length=100, db_collation='Modern_Spanish_CI_AS', blank=True, null=True)
    year_modelo = models.IntegerField(blank=True, null=True)
    correo = models.CharField(max_length=150, db_collation='Modern_Spanish_CI_AS', blank=True, null=True)
    observaciones = models.CharField(max_length=500, db_collation='Modern_Spanish_CI_AS', blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'estrategias_activas_renault'


class EstrategiasActivasVolkswagen(models.Model):
    id = models.BigIntegerField(primary_key=True)
    fecha = models.DateField(blank=True, null=True)
    year_estrategia = models.IntegerField(blank=True, null=True)
    mes_estrategia = models.CharField(db_column='mes_Estrategia', max_length=2, db_collation='Modern_Spanish_CI_AS', blank=True, null=True)  # Field name made lowercase.
    tipo_estrategia = models.CharField(max_length=100, db_collation='Modern_Spanish_CI_AS')
    estrategia = models.CharField(max_length=150, db_collation='Modern_Spanish_CI_AS', blank=True, null=True)
    estado = models.CharField(max_length=8, db_collation='Modern_Spanish_CI_AS')
    vin = models.CharField(max_length=20, db_collation='Modern_Spanish_CI_AS')
    placas = models.CharField(max_length=10, db_collation='Modern_Spanish_CI_AS', blank=True, null=True)
    id_estrategia = models.IntegerField()
    fecha_hora = models.DateTimeField(blank=True, null=True)
    contactado = models.IntegerField()
    nocontactado = models.IntegerField()
    total = models.IntegerField()
    status_citas = models.CharField(db_column='Status_Citas', max_length=150, db_collation='Modern_Spanish_CI_AS')  # Field name made lowercase.
    sub_tipificacion = models.CharField(db_column='Sub_tipificacion', max_length=150, db_collation='Modern_Spanish_CI_AS', blank=True, null=True)  # Field name made lowercase.
    tipo_contacto = models.CharField(db_column='[Tipo Contacto]', max_length=150, db_collation='Modern_Spanish_CI_AS')  # Field name made lowercase.
    efectivo = models.CharField(db_column='Efectivo', max_length=150, db_collation='Modern_Spanish_CI_AS')  # Field name made lowercase.
    usuarioasignado = models.CharField(max_length=50, db_collation='Modern_Spanish_CI_AS')
    visita = models.IntegerField()
    fecha_ini_orden_servicio = models.DateTimeField(db_column='FECHA_INI_ORDEN_SERVICIO', blank=True, null=True)  # Field name made lowercase.
    nombre_cliente = models.CharField(db_column='Nombre_Cliente', max_length=150, db_collation='Modern_Spanish_CI_AS', blank=True, null=True)  # Field name made lowercase.
    telefono = models.CharField(db_column='TELEFONO', max_length=50, db_collation='Modern_Spanish_CI_AS', blank=True, null=True)  # Field name made lowercase.
    celular = models.CharField(max_length=50, db_collation='Modern_Spanish_CI_AS', blank=True, null=True)
    direccion = models.CharField(db_column='DIRECCION', max_length=150, db_collation='Modern_Spanish_CI_AS', blank=True, null=True)  # Field name made lowercase.
    modelo = models.CharField(max_length=100, db_collation='Modern_Spanish_CI_AS', blank=True, null=True)
    year_modelo = models.IntegerField(blank=True, null=True)
    correo = models.CharField(max_length=150, db_collation='Modern_Spanish_CI_AS', blank=True, null=True)
    observaciones = models.CharField(max_length=500, db_collation='Modern_Spanish_CI_AS', blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'estrategias_activas_vw'

class EstrategiasActivasBonaparte(models.Model):
    id = models.BigIntegerField(primary_key=True)
    fecha = models.DateField(blank=True, null=True)
    year_estrategia = models.IntegerField(blank=True, null=True)
    mes_estrategia = models.CharField(db_column='mes_Estrategia', max_length=2, db_collation='Modern_Spanish_CI_AS', blank=True, null=True)  # Field name made lowercase.
    tipo_estrategia = models.CharField(max_length=100, db_collation='Modern_Spanish_CI_AS')
    estrategia = models.CharField(max_length=150, db_collation='Modern_Spanish_CI_AS', blank=True, null=True)
    estado = models.CharField(max_length=8, db_collation='Modern_Spanish_CI_AS')
    vin = models.CharField(max_length=20, db_collation='Modern_Spanish_CI_AS')
    placas = models.CharField(max_length=10, db_collation='Modern_Spanish_CI_AS', blank=True, null=True)
    id_estrategia = models.IntegerField()
    fecha_hora = models.DateTimeField(blank=True, null=True)
    contactado = models.IntegerField()
    nocontactado = models.IntegerField()
    total = models.IntegerField()
    status_citas = models.CharField(db_column='Status_Citas', max_length=150, db_collation='Modern_Spanish_CI_AS')  # Field name made lowercase.
    sub_tipificacion = models.CharField(db_column='Sub_tipificacion', max_length=150, db_collation='Modern_Spanish_CI_AS', blank=True, null=True)  # Field name made lowercase.
    tipo_contacto = models.CharField(db_column='[Tipo Contacto]', max_length=150, db_collation='Modern_Spanish_CI_AS')  # Field name made lowercase.
    efectivo = models.CharField(db_column='Efectivo', max_length=150, db_collation='Modern_Spanish_CI_AS')  # Field name made lowercase.
    usuarioasignado = models.CharField(max_length=50, db_collation='Modern_Spanish_CI_AS')
    visita = models.IntegerField()
    fecha_ini_orden_servicio = models.DateTimeField(db_column='FECHA_INI_ORDEN_SERVICIO', blank=True, null=True)  # Field name made lowercase.
    nombre_cliente = models.CharField(db_column='Nombre_Cliente', max_length=150, db_collation='Modern_Spanish_CI_AS', blank=True, null=True)  # Field name made lowercase.
    telefono = models.CharField(db_column='TELEFONO', max_length=50, db_collation='Modern_Spanish_CI_AS', blank=True, null=True)  # Field name made lowercase.
    celular = models.CharField(max_length=50, db_collation='Modern_Spanish_CI_AS', blank=True, null=True)
    direccion = models.CharField(db_column='DIRECCION', max_length=150, db_collation='Modern_Spanish_CI_AS', blank=True, null=True)  # Field name made lowercase.
    modelo = models.CharField(max_length=100, db_collation='Modern_Spanish_CI_AS', blank=True, null=True)
    year_modelo = models.IntegerField(blank=True, null=True)
    correo = models.CharField(max_length=150, db_collation='Modern_Spanish_CI_AS', blank=True, null=True)
    observaciones = models.CharField(max_length=500, db_collation='Modern_Spanish_CI_AS', blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'estrategias_activas_bonaparte'

class EstrategiasActivasByD(models.Model):
    id = models.BigIntegerField(primary_key=True)
    fecha = models.DateField(blank=True, null=True)
    year_estrategia = models.IntegerField(blank=True, null=True)
    mes_estrategia = models.CharField(db_column='mes_Estrategia', max_length=2, db_collation='Modern_Spanish_CI_AS', blank=True, null=True)  # Field name made lowercase.
    tipo_estrategia = models.CharField(max_length=100, db_collation='Modern_Spanish_CI_AS')
    estrategia = models.CharField(max_length=150, db_collation='Modern_Spanish_CI_AS', blank=True, null=True)
    estado = models.CharField(max_length=8, db_collation='Modern_Spanish_CI_AS')
    vin = models.CharField(max_length=20, db_collation='Modern_Spanish_CI_AS')
    placas = models.CharField(max_length=10, db_collation='Modern_Spanish_CI_AS', blank=True, null=True)
    id_estrategia = models.IntegerField()
    fecha_hora = models.DateTimeField(blank=True, null=True)
    contactado = models.IntegerField()
    nocontactado = models.IntegerField()
    total = models.IntegerField()
    status_citas = models.CharField(db_column='Status_Citas', max_length=150, db_collation='Modern_Spanish_CI_AS')  # Field name made lowercase.
    sub_tipificacion = models.CharField(db_column='Sub_tipificacion', max_length=150, db_collation='Modern_Spanish_CI_AS', blank=True, null=True)  # Field name made lowercase.
    tipo_contacto = models.CharField(db_column='[Tipo Contacto]', max_length=150, db_collation='Modern_Spanish_CI_AS')  # Field name made lowercase.
    efectivo = models.CharField(db_column='Efectivo', max_length=150, db_collation='Modern_Spanish_CI_AS')  # Field name made lowercase.
    usuarioasignado = models.CharField(max_length=50, db_collation='Modern_Spanish_CI_AS')
    visita = models.IntegerField()
    fecha_ini_orden_servicio = models.DateTimeField(db_column='FECHA_INI_ORDEN_SERVICIO', blank=True, null=True)  # Field name made lowercase.
    nombre_cliente = models.CharField(db_column='Nombre_Cliente', max_length=150, db_collation='Modern_Spanish_CI_AS', blank=True, null=True)  # Field name made lowercase.
    telefono = models.CharField(db_column='TELEFONO', max_length=50, db_collation='Modern_Spanish_CI_AS', blank=True, null=True)  # Field name made lowercase.
    celular = models.CharField(max_length=50, db_collation='Modern_Spanish_CI_AS', blank=True, null=True)
    direccion = models.CharField(db_column='DIRECCION', max_length=150, db_collation='Modern_Spanish_CI_AS', blank=True, null=True)  # Field name made lowercase.
    modelo = models.CharField(max_length=100, db_collation='Modern_Spanish_CI_AS', blank=True, null=True)
    year_modelo = models.IntegerField(blank=True, null=True)
    correo = models.CharField(max_length=150, db_collation='Modern_Spanish_CI_AS', blank=True, null=True)
    observaciones = models.CharField(max_length=500, db_collation='Modern_Spanish_CI_AS', blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'estrategias_activas_byd'
