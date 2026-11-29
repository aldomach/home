# Decisiones de arquitectura
2026-11-28. Registro inicial.
- ADR-001 Aceptada: dominio home.aldo.net.ar; blog permanece independiente.
- ADR-002 Aceptada: repositorio aldomach/home independiente; sin integración obligatoria.
- ADR-003 Propuesta: monolito modular FastAPI/Jinja2/HTMX/Alpine/Tailwind.
- ADR-004 Propuesta: SQLite, SQLAlchemy y Alembic.
- ADR-005 Aceptada: autorización del catálogo en servidor; no exponer enlaces privados ni compartir credenciales/sesiones con destinos.
- ADR-006 Propuesta: Docker Compose, loopback, Nginx existente; preservar servicios.
- ADR-007 Aceptada: documentación, avances, faltantes y decisiones versionados en Git; sin secretos ni inventario privado en repositorio público.
- ADR-008 Propuesta: monitoreo opcional posterior, sin dependencia obligatoria.
Registrar cambios con fecha, contexto, alternativas, decisión, consecuencias y estado. No modificar decisiones históricas sin dejar trazabilidad.

- ADR-009 Propuesta H1: HTML renderizado en servidor, CSS y JS locales mínimos; incorporar HTMX/Alpine/Tailwind/Lucide solo cuando aporten valor. Evitar CDN. Dependencias con rangos iniciales, lock y auditoría pendientes.
- ADR-010 H1: catálogo anónimo exclusivamente público; no simular roles ni exponer rutas privadas antes de autenticación real.

- ADR-011: adelantar autenticación respecto del CRUD administrativo para evitar rutas de escritura sin protección. No equivale a aprobar publicación en producción.
