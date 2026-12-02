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

- ADR-012: sesiones opacas aleatorias con hash en base, expiración fija de 8 horas, roles iniciales user/admin; todos los usuarios habilitados pueden ver entradas private; permisos granulares posteriores. Cookies Secure por defecto; excepción explícita exclusivamente para HTTP de laboratorio. Límite persistente 8 intentos/5 min por usuario y peer; detrás de proxy puede compartir bucket, revisar antes de publicar. Sin cuenta ni contraseña predeterminadas.

- ADR-013: administración inicial con formularios HTML POST, orden numérico, iconos locales predefinidos y eliminación explícitamente confirmada. Categorías no vacías no se eliminan. Nuevos servicios privados y deshabilitados por defecto. Sin migración adicional. Errores HTTP inicialmente; UX y auditoría pendientes.

- ADR-014: dirección visual confirmada: dashboard oscuro compacto y modular por categorías; métricas y widgets opcionales, sin filtrar datos privados. Diseño detallado propuesto en VISUAL-DESIGN.md.
- ADR-015: contrato de integración versionado requerido; Home Connect es nombre y diseño provisional. Registro sujeto a aprobación, token por servicio, telemetría limitada al propio servicio, independencia y ausencia de ejecución de plugins externos dentro de Home. Ver HOME-CONNECT.md.

- ADR-016: control explícito de alcance por objetivos y bloque activo, criterios de aceptación, evidencia y registro de desviaciones. ROADMAP establece prioridad operativa; MASTER conserva requisitos. Cambios de alcance requieren aprobación. No implica protección automática de rama ni CI ya implementada.
