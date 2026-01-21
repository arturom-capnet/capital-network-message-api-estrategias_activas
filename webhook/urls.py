from django.urls import path

from . import views


urlpatterns = [

    path("webhook/", views.WebHookAPI.as_view(), name="webhook")
]