# Historial de cambios
## 0.1.0 — 2026-11-28 — documentación inicial
- Definición del portal, arquitectura propuesta, requisitos, seguridad y hoja de ruta.
- Incorporación de seguimiento de avances, pendientes y decisiones en Git.
- Sin implementación de aplicación ni despliegue; versión documental, no release de software.

## 0.1.0-dev — H1 (2026-11-28)
- Esqueleto web, migración, catálogo público, búsqueda, tema, Docker local y pruebas escritas.
- Sin pruebas ejecutadas, sin despliegue; autenticación y administración pendientes.

### H1.1 — revisión estática
- Catálogo leído una sola vez por solicitud; filtros sobre resultados ya autorizados.
- Validación de puertos URL y health de ambas tablas.
- Pruebas adicionales de regresión y persistencia; ejecución bloqueada por DNS del entorno.

### Validación ARM64
- Build y ocho pruebas aprobadas en 5ec100f (evidencia de terminal del propietario).
- Configurar path_separator de Alembic; revalidación pendiente.

### Smoke test local
- Arranque Docker y catálogo público confirmados en arm-dos; consumo puntual registrado. Persistencia tras recreación pendiente de comprobación.

- Persistencia del volumen y estado healthy confirmados tras recreación.

### Autenticación inicial (desarrollo)
- Usuarios Argon2id, sesiones, CSRF, limitación de intentos, catálogo por rol y acceso administrativo protegido.
- Migración 0002, CLI de alta y pruebas pendientes de ejecución. Sin TOTP, auditoría ni CRUD todavía.

- Validación ARM64 de autenticación: 11 pruebas aprobadas; advertencias reducidas de nueve a una. Actualización del volumen existente pendiente.

- Migración 0002 sobre volumen existente, backup íntegro y alta de administrador confirmados. Etiquetado de imagen anterior fallido; registrar limitación de rollback.

### H2 — panel administrativo inicial
- CRUD de aplicaciones y categorías, visibilidad, habilitación, orden e iconos; autorización admin y CSRF en escrituras. Tres pruebas nuevas pendientes de ejecución.

- Validación H2 ARM64: 14 pruebas aprobadas; procedimiento de pruebas corregido para excluir respaldos privados. Imagen pre-h2 conservada; actualización local pendiente.

- Documentar dirección visual modular y contrato propuesto Home Connect para integración de futuras aplicaciones; no implementados todavía.

- Control de alcance: matriz de objetivos, hoja de ruta con bloque activo, criterios de cierre e instrucciones obligatorias para asistentes. Sin cambios de aplicación.
