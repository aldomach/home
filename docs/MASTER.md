# Home — Documento maestro v0.1.0
Fecha: 2026-11-28. Estado: diseño; implementación no verificada.

## Objetivo y alcance
Portal central en home.aldo.net.ar, independiente del blog aldo.net.ar y de cada aplicación enlazada. No reescribir, intermediar ni compartir autenticación con servicios externos. Proyecto Git y contenedor propios.

## Arquitectura propuesta
Nginx existente termina HTTPS y dirige únicamente el virtual host del portal a un puerto loopback libre del contenedor. FastAPI, Jinja2, HTMX, Alpine.js, Tailwind, Lucide, SQLAlchemy, Alembic, SQLite persistente, Uvicorn. Monolito modular; ARM64 y AMD64. Dependencias versionadas; recursos estáticos locales. No acceso al socket Docker ni bases de otras aplicaciones.
```mermaid
flowchart TD
  U[Usuario] --> N[Nginx HTTPS]
  N --> P[Home - contenedor independiente]
  P --> D[(SQLite persistente)]
  P --> B[Respaldos protegidos]
  U --> S[Servicios externos con autenticación propia]
```

## Requisitos funcionales
- RF01: catálogo responsive con tarjetas, iconos, descripciones y enlaces.
- RF02: categorías dinámicas, etiquetas, búsqueda y ordenamiento.
- RF03: panel CRUD de enlaces y categorías; habilitar, ocultar y eliminar.
- RF04: visibilidad pública, privada y administrativa, aplicada en servidor.
- RF05: inicio/cierre de sesión, roles, permisos y TOTP.
- RF06: tema oscuro/claro, favoritos y vista lista/cuadrícula.
- RF07: exportación/importación JSON autorizada.
- RF08: auditoría administrativa.
- RF09: configuración y datos persistentes; respaldo/restauración.
- RF10: futuro estado, estadísticas y notificaciones opcionales, sin dependencia obligatoria.

## Seguridad y requisitos no funcionales
Privados por defecto para nuevas entradas; no filtrar datos privados por HTML, API, buscador, metadatos, caché, exportaciones ni logs públicos. Comprobar autorización en cada solicitud y objeto. Sesiones propias con cookies host-only Secure, HttpOnly y SameSite; CSRF, escape de contenido, CSP, Argon2id, rate limiting, TOTP y recuperación segura. Validar esquemas URL; evitar javascript/data, credenciales incrustadas y redirecciones abiertas. No realizar peticiones a destinos arbitrarios desde el backend; futuro monitoreo requiere controles SSRF. Contenedor no root y mínimo privilegio. No guardar credenciales externas. Repositorio público: jamás registrar inventario privado real, secretos, datos de producción ni respaldos. Ninguna publicación antes de pruebas de autorización. Cada servicio conserva su propia seguridad; ocultar un enlace no sustituye firewall o VPN.

## Navegación y diseño
Inicio, favoritos, todas las aplicaciones, categorías, perfil y administración según permisos. Categorías sugeridas: infraestructura, administración, desarrollo, productividad, web, documentación, herramientas. Tema oscuro por defecto, claro opcional; azul principal; tarjetas compactas, buscador central, navegación móvil. Catálogo real cargado mediante administración, no desde Git.

## Modelo de datos
User, Role, Permission, Session, Category, Tag, Application, ApplicationTag, Favorite, AuditEvent, Setting. Application: nombre, descripción, URL, categoría, etiquetas, icono, color, visibilidad, habilitado, orden, indicador VPN, notas privadas. Relaciones y restricciones de unicidad/FK; migraciones Alembic. Secretos de autenticación protegidos.

## Módulos
core, database, catalog, categories, auth, users, admin, search, themes, favorites, backup, audit. Catalog y Search reciben contexto de autorización y devuelven solo registros permitidos. Auth gestiona identidad y sesiones; Admin invoca servicios de dominio; Backup genera copias coherentes de SQLite y archivos persistentes. API versionada opcional. Futuro: monitoring, notifications, analytics, integrations.

## Despliegue y operación
Docker Compose independiente; configuración Nginx específica, puerto local por confirmar, TLS existente sin modificar otros hosts. Separar código, configuración local, datos, imágenes y respaldos. Secretos fuera de Git. Documentar instalación, actualización, migración, verificación, backup y rollback. Verificar DNS/TLS, puertos, servicios existentes y restauración en entorno aislado antes de producción. No desplegar automáticamente desde commits sin aprobación. Coste incremental objetivo cero, no garantía.

## Pruebas y aceptación
Pytest y Playwright propuestos: CRUD, permisos por rol, ausencia de información privada en respuestas anónimas, CSRF, sesiones, TOTP, búsqueda, móvil, persistencia tras recrear contenedor, restauración, build ARM64/AMD64. Verificar que el portal y los servicios enlazados operan independientemente. No marcar cumplido sin evidencia.

## Hitos
Consultar BACKLOG.md y STATUS.md. Licencia, versiones exactas, puerto y retención pendientes de decisión. Esta es una versión reconstruida y adaptada al repositorio público a partir de las decisiones de conversación; no contiene inventario privado.

## Ampliación de alcance — dashboard e integración
- RF11: dashboard modular compacto por categorías, widgets opcionales y configuración de presentación; ver [VISUAL-DESIGN.md](VISUAL-DESIGN.md).
- RF12: API versionada Home Connect para registro controlado, heartbeat, métricas y eventos de aplicaciones independientes; SDK y ejemplos para IA/Codex. Ver [HOME-CONNECT.md](HOME-CONNECT.md). La integración es opcional y no cambia la seguridad de los destinos.

## Control de alcance
[PROJECT-CONTROL.md](PROJECT-CONTROL.md) vincula objetivos, requisitos y criterios de aceptación. [ROADMAP.md](ROADMAP.md) establece el orden operativo vigente sin borrar hitos ni requisitos anteriores. Cambios de alcance requieren aprobación explícita del propietario.
