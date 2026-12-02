# Hoja de ruta operativa — fuente de prioridad
Fecha: 2026-11-29. No confundir con los hitos históricos del MASTER/BACKLOG. Esta secuencia concreta el orden de trabajo actual; no elimina requisitos previos.

| Bloque | Estado | Objetivos | Criterios de cierre |
|---|---|---|---|
| B01 Dashboard y administración UX | ACTIVO | OBJ-01,02,03,04 | Categorías compactas, responsive, tema y búsqueda conservados; toggle autorizado con CSRF, estado/aviso y confirmación; regresión aprobada y revisión visual |
| B02 Seguridad y administración | Pendiente | OBJ-03,04,09 | Etiquetas, favoritos/vistas, gestión de usuarios, TOTP, auditoría, recuperación, import/export y respaldo/restauración según MASTER; pruebas de permisos y privacidad |
| B03 Home Connect v1 | Pendiente | OBJ-05,06,07 | Contrato estable, registro aprobado, tokens acotados/revocables, heartbeat/stale, aislamiento, documentación y ejemplo SDK |
| B04 Widgets y monitoreo | Pendiente | OBJ-02,04,07,08 | Widgets configurables, datos reales y permisos; checks salientes solo con mitigación SSRF; historial y retención, notificaciones según alcance |
| B05 Validación y publicación | Pendiente | OBJ-04,05,09,10,11,12 | CI, dependencias reproducibles/auditadas, ARM64/AMD64, restauración, rollback, consumo y autorización expresa de publicación; Nginx/HTTPS sin afectar servicios |

## Bloque activo B01
- B01.1: rediseño inicio compacto con categorías agrupadas y búsqueda/tema conservados; no añadir métricas falsas, no tocar esquema si no es necesario.
- B01.2: toggle administrativo, visibilidad clara, aviso de deshabilitación y confirmación; autorización/CSRF en servidor.
- B01.3: vista previa y errores amigables, revisión responsive y regresión de privacidad.
- B01.4: pruebas y revisión del propietario; cerrar únicamente con evidencia.
Único próximo paso: B01.1. No iniciar API, agentes ni gráficos reales mientras B01 esté abierto, salvo cambio explícito de prioridad o bloqueo documentado.
Pendientes transversales: licencia, lock, CI, advertencia Starlette/httpx, AMD64, restauración. No perderlos; atender al bloque pertinente o antes si impiden validarlo.
