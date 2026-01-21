from django.urls import path
from rest_framework.urlpatterns import format_suffix_patterns
from .views import *

# API endpoints
urlpatterns = format_suffix_patterns([
    path('ford/', EstrategiasActivasFordView.as_view()),
    path('mazda/', EstrategiasActivasMazdaView.as_view()),
    path('mercedes_benz/', EstrategiasActivasMercedesBenzView.as_view()),
    path('motorysa_mitsubishi/', EstrategiasActivasMotorysaMitsubishiView.as_view()),
    path('renault/', EstrategiasActivasRenaultView.as_view()),
    path('volkswagen/', EstrategiasActivasVolkswagenView.as_view()),
    path('Bonaparte/', EstrategiasActivasBonaparteView.as_view()),
    path('ByD/', EstrategiasActivasByDView.as_view())
])
