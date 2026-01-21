from dataclasses import field, fields
from rest_framework import serializers
from .models import  EstrategiasActivasBonaparte, EstrategiasActivasByD,EstrategiasActivasFord, EstrategiasActivasMazda, EstrategiasActivasMercedesBenz, EstrategiasActivasMotorysaMitsubishi, EstrategiasActivasRenault, EstrategiasActivasVolkswagen

class EstrategiasActivasFordSerializer (serializers.ModelSerializer):
    class Meta:
        model = EstrategiasActivasFord
        fields = '__all__'


class EstrategiasActivasMazdaSerializer (serializers.ModelSerializer):
    class Meta:
        model = EstrategiasActivasMazda
        fields = '__all__'


class EstrategiasActivasMercedesBenzSerializer (serializers.ModelSerializer):
    class Meta:
        model = EstrategiasActivasMercedesBenz
        fields = '__all__'


class EstrategiasActivasMotorysaMitsubishiSerializer (serializers.ModelSerializer):
    class Meta:
        model = EstrategiasActivasMotorysaMitsubishi
        fields = '__all__'


class EstrategiasActivasRenaultSerializer (serializers.ModelSerializer):
    class Meta:
        model = EstrategiasActivasRenault
        fields = '__all__'


class EstrategiasActivasVolkswagenSerializer (serializers.ModelSerializer):
    class Meta:
        model = EstrategiasActivasVolkswagen
        fields = '__all__'

class EstrategiasActivasBonaparteSerializer (serializers.ModelSerializer):
    class Meta:
        model = EstrategiasActivasBonaparte
        fields = '__all__'

class EstrategiasActivasByDSerializer (serializers.ModelSerializer):
    class Meta:
        model = EstrategiasActivasByD
        fields = '__all__'
