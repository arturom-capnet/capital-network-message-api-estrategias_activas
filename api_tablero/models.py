from django.db import models

# Create your models here.

class VTracker(models.Model):
    id = models.BigIntegerField(primary_key= True)
    id_hd = models.DecimalField(max_digits=18, decimal_places=0)    
    no_orden = models.CharField(max_length=25)
    placas = models.CharField(max_length=10, blank=True, null=True) 
    fecha = models.DateField(blank=True, null=True)
    telefono_agencia = models.CharField(max_length=10)
    tecnico = models.CharField(max_length=60, blank=True, null=True)
    asesor = models.CharField(max_length=150, blank=True, null=True)
    vehiculo = models.CharField(max_length=250, blank=True, null=True)
    hora_llegada = models.DateTimeField(blank=True, null=True)
    hora_inicio_asesor = models.DateTimeField(blank=True, null=True)
    hora_fin_asesor = models.DateTimeField(blank=True, null=True)
    hora_promesa = models.DateTimeField(blank=True, null=True)
    hora_grabado = models.CharField(max_length=5, blank=True, null=True)
    inicio_tecnico = models.DateTimeField(blank=True, null=True)
    fin_tecnico = models.DateTimeField(blank=True, null=True)
    detenido = models.CharField(max_length=5, blank=True, null=True)
    servicio_capturado = models.CharField(max_length=500, blank=True, null=True)
    inicio_tecnico_lavado = models.DateTimeField(blank=True, null=True)
    fin_tecnico_lavado = models.DateTimeField(blank=True, null=True)
    ultima_actualizacion = models.IntegerField(blank=True, null=True)
    motivo_paro = models.CharField(max_length=22, blank=True, null=True)

    class Meta:
        managed = False  # Created from a view. Don't remove.
        db_table = 'v_tracker'


class VInformacion(models.Model):
    no_orden = models.CharField(max_length=25)
    id_hd = models.BigAutoField(primary_key=True)
    vin = models.CharField(max_length=50, blank=True, null=True)
    kilometraje = models.IntegerField(blank=True, null=True)
    asesor = models.CharField(max_length=150, blank=True, null=True)
    cliente = models.CharField(max_length=200, blank=True, null=True)
    telefono = models.CharField(max_length=50, blank=True, null=True)
    email = models.CharField(max_length=100, blank=True, null=True)
    placas = models.CharField(max_length=10, blank=True, null=True)
    vehiculo = models.CharField(max_length=250, blank=True, null=True)
    modelo = models.CharField(max_length=1)
    color = models.CharField(max_length=1)
    tecnico = models.CharField(max_length=10, blank=True, null=True)
    fecha_hora_ingreso = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False  # Created from a view. Don't remove.
        db_table = 'v_informacion'


class VUsuarios(models.Model):
    id = models.BigAutoField(primary_key=True)
    cvegrupo = models.IntegerField(db_column='cveGrupo')  # Field name made lowercase.
    cveperfil = models.IntegerField(db_column='cvePerfil')  # Field name made lowercase.
    cveusuario = models.CharField(db_column='cveUsuario', max_length=15)  # Field name made lowercase.
    pass_field = models.CharField(db_column='Pass', max_length=100)  # Field name made lowercase. Field renamed because it was a Python reserved word.
    nombre = models.CharField(db_column='Nombre', max_length=150, blank=True, null=True)  # Field name made lowercase.
    correoe = models.CharField(db_column='correoE', max_length=100, blank=True, null=True)  # Field name made lowercase.
    color = models.CharField(db_column='Color', max_length=50, blank=True, null=True)  # Field name made lowercase.
    cveasesor = models.CharField(db_column='cveAsesor', max_length=20, blank=True, null=True)  # Field name made lowercase.
    id = models.BigIntegerField(primary_key=True)
    last_login = models.CharField(max_length=1)
    is_superuser = models.IntegerField(db_column='Is_superuser')  # Field name made lowercase.
    last_name = models.DateTimeField()
    is_staff = models.IntegerField()
    is_active = models.IntegerField()
    date_joined = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False  # Created from a view. Don't remove.
        db_table = 'v_usuarios'

class VTecnicos(models.Model):
    id_empleado = models.CharField(primary_key=True, db_column='ID_EMPLEADO', max_length=10)  # Field name made lowercase.     
    id_tipo_empleado = models.CharField(db_column='ID_TIPO_EMPLEADO', max_length=10, blank=True, null=True)  # Field name made lowercase.
    nombre_empleado = models.CharField(db_column='NOMBRE_EMPLEADO', max_length=60, blank=True, null=True)  # Field name made lowercase.
    nivel = models.CharField(db_column='NIVEL', max_length=1, blank=True, null=True)  # Field name made lowercase.
    bahia = models.IntegerField(db_column='BAHIA', blank=True, null=True)  # Field name made lowercase.      
    express = models.BooleanField(db_column='EXPRESS', blank=True, null=True)  # Field name made lowercase.  
    color_tecnico = models.CharField(db_column='COLOR_TECNICO', max_length=25, blank=True, null=True)  # Field name made lowercase.
    hora_ent_lv = models.CharField(db_column='HORA_ENT_LV', max_length=5, blank=True, null=True)  # Field name made lowercase.
    hora_sal_lv = models.CharField(db_column='HORA_SAL_LV', max_length=5, blank=True, null=True)  # Field name made lowercase.
    hora_comer = models.CharField(db_column='HORA_COMER', max_length=5, blank=True, null=True)  # Field name made lowercase.
    hora_ent_s = models.CharField(db_column='HORA_ENT_S', max_length=5, blank=True, null=True)  # Field name made lowercase.
    hora_sal_s = models.CharField(db_column='HORA_SAL_S', max_length=5, blank=True, null=True)  # Field name made lowercase.
    id_asesor = models.CharField(db_column='ID_ASESOR', max_length=10, blank=True, null=True)  # Field name made lowercase.
    nombre_asesor = models.CharField(db_column='NOMBRE_ASESOR', max_length=50, blank=True, null=True)  # Field name made lowercase.
    no_emp_asesor = models.IntegerField(db_column='NO_EMP_ASESOR', blank=True, null=True)  # Field name made lowercase.
    jefe_taller = models.BooleanField(db_column='JEFE_TALLER', blank=True, null=True)  # Field name made lowercase.
    hora_ent_d = models.CharField(db_column='HORA_ENT_D', max_length=5, blank=True, null=True)  # Field name made lowercase.
    hora_sal_d = models.CharField(db_column='HORA_SAL_D', max_length=5, blank=True, null=True)  # Field name made lowercase.
    hora_comer_s = models.CharField(db_column='HORA_COMER_S', max_length=5, blank=True, null=True)  # Field name made lowercase.
    hora_comer_d = models.CharField(db_column='HORA_COMER_D', max_length=5, blank=True, null=True)  # Field name made lowercase.
    id_empleado_bi = models.CharField(db_column='ID_EMPLEADO_BI', max_length=10, blank=True, null=True)  # Field name made lowercase.
    min_comer_lv = models.IntegerField(db_column='MIN_COMER_LV', blank=True, null=True)  # Field name made lowercase.
    min_comer_s = models.IntegerField(db_column='MIN_COMER_S', blank=True, null=True)  # Field name made lowercase.
    min_comer_d = models.IntegerField(db_column='MIN_COMER_D', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False  # Created from a view. Don't remove.
        db_table = 'v_tecnicos'


class VOperacionesTecnico(models.Model):
    id = models.BigIntegerField(primary_key=True)
    id_hd = models.DecimalField(max_digits=18, decimal_places=0, blank=True, null=True)
    vin = models.CharField(max_length=50, blank=True, null=True)
    no_orden = models.CharField(max_length=25, blank=True, null=True)
    placas = models.CharField(max_length=10, blank=True, null=True)
    tecnico = models.CharField(max_length=60, blank=True, null=True)
    asesor = models.CharField(max_length=150, blank=True, null=True)
    vehiculo = models.CharField(max_length=250, blank=True, null=True)
    fecha_llegada = models.DateField(blank=True, null=True)
    hora_promesa = models.DateTimeField(blank=True, null=True)
    cliente = models.CharField(max_length=200, blank=True, null=True)
    servicio_capturado = models.CharField(max_length=500, blank=True, null=True)

    class Meta:
        managed = False  # Created from a view. Don't remove.
        db_table = 'v_operaciones_tecnico'


class VInformacionCitas(models.Model):
    id_hd = models.AutoField(primary_key=True)
    no_cita = models.CharField(max_length=25)
    no_orden = models.CharField(max_length=25)
    cliente = models.CharField(max_length=200, blank=True, null=True)
    hora_llegada = models.DateTimeField(blank=True, null=True)
    hora_retiro = models.DateTimeField(blank=True, null=True)
    placas = models.CharField(max_length=10, blank=True, null=True)
    vin = models.CharField(max_length=50, blank=True, null=True)
    vehiculo = models.CharField(max_length=250, blank=True, null=True)
    color = models.CharField(max_length=25, blank=True, null=True)

    class Meta:
        managed = False  # Created from a view. Don't remove.
        db_table = 'v_informacion_citas'  


class VInformacionCrm(models.Model):
    id = models.BigIntegerField(primary_key=True)
    vin = models.CharField(max_length=50, blank=True, null=True)      
    no_placas = models.CharField(max_length=10, blank=True, null=True)
    year_modelo = models.CharField(max_length=4)
    modelo = models.CharField(max_length=250, blank=True, null=True)  
    color = models.CharField(max_length=5)
    kilometraje = models.IntegerField(blank=True, null=True)
    cilindros = models.CharField(max_length=1)
    cliente = models.CharField(max_length=200, blank=True, null=True) 
    email = models.CharField(max_length=28)
    telefono = models.CharField(max_length=10)
    telefono_alt = models.CharField(max_length=10)
    fecha_orden = models.DateField(blank=True, null=True)

    class Meta:
        managed = False  # Created from a view. Don't remove.
        db_table = 'v_informacion_crm'
    
