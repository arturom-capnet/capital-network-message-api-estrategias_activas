# Capital Network Message API

## Colocar de prefencia en el puerto 8020, si no está ocupado

-API para la integración de Mensajes por WhatsApp

- api_whatsapp: abstracción para interacción con Chat API por medio de API REST

- api_tablero: métodos para exponer información del tablero referente a lo necesario para  Agenda de citas en línea, Order Tracking y SSL.

# Lista de Endpoints de api_tablero

- tablero/tracker/ : Información referente a Order Tracking, equivalente a la vista `v_tracker` de capnet_apps.

- tablero/info/ : Información necesaria para SSL proveniente de `tb_citas_header_nw` , equivalente a `v_informacion`.

- tablero/usuarios/ : Obtener información de los asesores y/o usuarios en general, tal como en `v_usuarios` de capnet_apps.

- tablero/usuarios/login/ : Obtiene información para el inicio de sesión en SSL, parecido a `v_usuarios`.

- tablero/tecnicos/ : Información del técnico tal como en `v_tecnicos` de capnet_apps.

- tablero/ordenes_activas/ : Información referente a la primer vista usada por SSL llamada `v_operaciones_tecnico`, en donde se obtenían las ordenes en curso.

#### Mas info en la wiki de este proyecto.

