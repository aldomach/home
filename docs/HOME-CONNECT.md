# Home Connect — propuesta de contrato v1
Estado: diseño, no implementado. Nombre provisional.
## Objetivo
Permitir a proyectos nuevos o existentes, incluidos los desarrollados con IA/Codex, incorporarse al catálogo y reportar estado sin modificar Home ni depender de él para funcionar.
## Contrato propuesto
- POST /api/v1/integrations/registrations: solicitud idempotente de registro con identificador estable, nombre, descripción, versión, URL, categoría sugerida e icono permitido. Credencial de enrolamiento limitada; registro pendiente de aprobación administrativa, privado y deshabilitado por defecto.
- POST /api/v1/integrations/me/heartbeat: token dedicado al servicio; estado, versión, instante de medición, métricas tipadas y acotadas. Identidad derivada del token, nunca del identificador aportado por el cliente.
- POST /api/v1/integrations/me/events: eventos estructurados opcionales, sin secretos ni texto arbitrario no limitado.
- GET /healthz: contrato mínimo opcional del servicio externo; respuesta pequeña sin detalles sensibles. Home podrá comprobar destinos explícitamente autorizados, no URLs arbitrarias del catálogo.
- API JSON versionada y documentación OpenAPI de integración sin exponer inventario privado. SDK Python ligero y ejemplos curl/Node.js; manifiesto de capacidades declarativo; no ejecutar código de terceros dentro del portal.
## Seguridad
Tokens de alta y de servicio separados, aleatorios, almacenados como hash, con alcance mínimo, expiración/revocación/rotación; nunca en URL, Git, logs o frontend. TLS, cuotas, límites de tamaño, validación de esquema, auditoría, idempotencia y protección frente a replay según tipo de evento. Un token de telemetría no puede editar catálogo, leer otros servicios o cambiar visibilidad. Administrador aprueba registro y métricas visibles. Aplicar autorización del catálogo también a widgets, históricos y APIs. No compartir autenticación con aplicaciones. Para checks salientes: allowlist explícita, DNS/IP y redirecciones verificadas, límites de tiempo/tamaño, aislamiento y protección SSRF (bloquear metadata cloud y redes no autorizadas). Sin acceso al socket Docker. No incorporar credenciales reales ni URLs privadas al repo público.
## Estado y presentación
unknown, healthy, degraded, unhealthy, stale; enlace sin monitoreo se distingue de estado operativo. Último contacto, origen de datos y antigüedad visibles según permiso. Estado reportado por servicio no equivale a disponibilidad comprobada externamente. Heartbeat inicial sugerido 60 s y stale tras 180 s, configurable. No bloquear aplicación externa si Home cae: timeout corto, backoff, envío opcional en segundo plano del servicio, sin cola ilimitada.
## Ejemplo ficticio de payload
```json
{"schema_version":1,"status":"healthy","version":"1.2.0","metrics":{"queue_depth":2,"uptime_seconds":3600}}
```
## Fases y aceptación
1. Especificar esquemas, autorización, registro y tokens; pruebas de aislamiento entre servicios y aprobación.
2. Heartbeat, expiración y widgets; pruebas de stale, datos inválidos y falta de permisos.
3. Adaptadores de healthcheck externos y métricas; pruebas SSRF y límites de recursos.
4. SDK, ejemplos, eventos, histórico y retención configurable; integración opcional con Monitor Internet mediante API de solo lectura, sin duplicar su motor.
No publicar ni marcar implementado hasta pruebas y revisión de seguridad.
