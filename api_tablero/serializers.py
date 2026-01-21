from dataclasses import field, fields
from rest_framework import serializers
from .models import VInformacionCitas, VTracker, VInformacion, VUsuarios, VTecnicos, VOperacionesTecnico, VInformacionCrm

class VTrackerSerializer (serializers.ModelSerializer):
    class Meta:
        model = VTracker
        fields = '__all__'


class VInformacionSerializer(serializers.ModelSerializer):
    class Meta:
        model = VInformacion
        fields = '__all__'


class VUsuariosSerializer(serializers.ModelSerializer):
    class Meta: 
        model = VUsuarios
        fields = '__all__'


class VTecnicosSerializer(serializers.ModelSerializer):
    class Meta:
        model=VTecnicos
        fields = '__all__'


class VOperacionesTecnicoSerializer(serializers.ModelSerializer):
    class Meta:
        model=VOperacionesTecnico
        fields = ['no_orden']


class VInformacionCitasSerializer(serializers.ModelSerializer):
    class Meta:
        model = VInformacionCitas
        fields = '__all__'


class VInformacionCrmSerializer(serializers.ModelSerializer):
    class Meta:
        model = VInformacionCrm
        fields = '__all__'