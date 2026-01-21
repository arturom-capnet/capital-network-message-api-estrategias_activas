import requests as rq
from django.conf import settings


class WhatsApp:
    def __init__(self) -> None:
        self.uri_base = settings.URL_CHAT_API
        self.instancia = settings.ID_INSTANCIA_WHATSAPP
        self.token = settings.TOKEN_WHATSAPP
        self.url_file = f"{self.uri_base}/instance{self.instancia}/sendFile?token={self.token}"
        self.url_message = f"{self.uri_base}/instance{self.instancia}/sendMessage?token={self.token}"

    def envia_mensaje(self, prefijo, numero, mensaje, imagen_url=None):

        """
        Params
        - prefijo : Prefijo telefónico 52-MX, 57-COL, 593-ECU
        - numero : Número de teléfono a 10 digitos
        - mensaje : Cadena de texto UTF-8 o UTF-16 Texto enriquecido
        - imagen_url : URL de la imagen a enviar

        """

        if imagen_url:
            data = {
                "phone": str(prefijo) + str(numero),
                "body": imagen_url,  # link de imagen
                "filename": "imagen.jpg",
                "caption": mensaje,
            }

            post_msg = rq.post(self.url_file, data)
            estado = True if post_msg.status_code == 200 else False
            print(post_msg.text)
            return estado

        else:
            data = {"phone": str(prefijo) + str(numero), "body": mensaje}
            post_msg = rq.post(self.url_message, data)
            estado = True if post_msg.status_code == 200 else False
            print(post_msg.text)
            return estado
