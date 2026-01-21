cd C:\inetpub\wwwroot\Mazda_Colombia\Mazda_CasaToro\capital-network-message-api-estrategias_activas
call .\venv\scripts\activate
call daphne -b 201.150.44.27 -p 8312 API.asgi:application
