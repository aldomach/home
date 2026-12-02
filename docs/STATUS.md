# Estado del proyecto
Actualizado: 2026-11-29.

| Hito | Estado | Evidencia |
|---|---|---|
| H0 Diseño | Documentado; revisión pendiente | MASTER.md y DECISIONS.md |
| H1 Base y portal | Pruebas ARM64 y smoke test aprobados; cierre pendiente | Rama develop/h1-portal |
| H2 Administración | CRUD inicial; 14 pruebas aprobadas; alta y habilitación confirmadas en navegador | Módulo admin |
| H3 Seguridad | Base validada; TOTP y auditoría pendientes | Migración 0002 y módulo auth |
| H4 Personalización | Pendiente | — |
| H5 Despliegue | Pendiente | — |
| H6 Validación | Pendiente | — |
| H7 Monitoreo opcional | Futuro | — |

Confirmado: repositorio inicialmente vacío, rama main, público y permisos de escritura; dominio comunicado como disponible por el propietario, DNS y HTTPS no comprobados. No se ha modificado el VPS.
Próximo paso vigente: B01.1, dashboard compacto. Consultar ROADMAP.md para prioridades actuales; las entradas históricas inferiores no sustituyen este próximo paso.
Bloqueos/decisiones: licencia, puerto libre, versiones, retención, validación de infraestructura. No cargar datos privados hasta contar con controles verificados.
Actualizar este archivo en cada hito con commit, pruebas ejecutadas, resultado, pendientes y próximo paso.

H1: FastAPI/Jinja2, SQLite/Alembic, catálogo exclusivamente público, filtros, tema, seed explícito del blog, Compose local y pruebas escritas. Sin autenticación ni CRUD aún. No se han ejecutado pruebas ni builds en esta sesión; no desplegar. Ver DEVELOPMENT.md.

## H1.1 — revisión estática y validación
Intento de clonar en entorno de ejecución: falló por DNS (Could not resolve host: github.com). No se ejecutó pytest. Se revisó el código vía conector GitHub: se unificó la lectura de catálogo para evitar consultas duplicadas, se endureció la validación del puerto URL y se amplió la cobertura de filtros, escape y persistencia. Validación efectiva pendiente; PR #1 sigue en borrador. No hubo despliegue.

## Validación en arm-dos — 2026-11-29 UTC
Evidencia: salida de terminal suministrada por el propietario, commit 5ec100f. Clon y autenticación SSH mediante Deploy Key dedicada confirmados; dry-run sin errores (sin escritura real). Docker requiere sudo; puerto 8095 sin listener en comprobación inicial. Build ARM64 correcto en 32,2 s; Python 3.12.16; pytest 8 passed, 9 warnings en 1,32 s. Pruebas de catálogo público, filtros, rutas privadas ausentes, health, escape, URLs y persistencia SQLite aprobadas. Advertencias: una de Starlette/httpx y ocho de Alembic path_separator. Se agrega path_separator=os; requiere revalidación. No se cambia httpx sin validar compatibilidad. Compose run creó red y volumen del proyecto, sin publicar puertos. Pendientes: smoke test de servicio y persistencia del volumen, revisión visual, CI, lock, AMD64. Nginx no modificado.

## Smoke test local — 2026-11-29 UTC
Evidencia de terminal del propietario sobre 33fc111: reconstrucción exitosa en 1,4 s, arranque de home-home-1 con binding 127.0.0.1:8095, seed del blog correcto, health HTTP OK y HTML del catálogo confirmado. Docker Stats: 52,96 MiB RAM, CPU 0,16%, 2 PIDS (muestra puntual). Recreación exitosa del contenedor; falta comprobar el catálogo después de recrear y estado healthy. Las ocho pruebas mostradas corresponden a la ejecución anterior a la corrección Alembic; revalidación pendiente. Sin cambios Nginx ni publicación externa.

## Persistencia confirmada — 2026-11-29 UTC
Evidencia de terminal del propietario: tras recrear el contenedor de 33fc111, /healthz devuelve OK, catálogo conserva el blog, Docker healthy y logs de Uvicorn con HTTP 200. Repositorio local sincronizado a e0914a4, limpio. Pendientes H1: revalidación de advertencias, navegador, CI, dependencias y AMD64. Próximo bloque: autenticación antes de CRUD. No publicar todavía.

## Autenticación inicial
Implementados usuarios locales, Argon2id, sesiones opacas con hash en SQLite (8 h), cookies seguras por defecto, CSRF, límites persistentes por usuario y peer, roles user/admin, catálogo autorizado y página administrativa protegida sin CRUD. Alta interactiva CLI. Pruebas nuevas escritas, no ejecutadas. Pendientes TOTP, auditoría, recuperación, permisos granulares, revisión del límite detrás de proxy y pruebas de producción. Mantener contenedor anterior hasta validar en aislamiento; no publicar.

## Validación de autenticación — 2026-11-29 UTC
Evidencia de terminal del propietario, commit 9235551: build ARM64 exitoso en 18,7 s, pytest 11 passed, 1 warning en 5,76 s. Roles, cierre y revocación de sesión, CSRF, límite de intentos y usuario deshabilitado aprobados junto a las ocho pruebas previas. Advertencias Alembic resueltas; queda Starlette/httpx. Migración 0002 validada en bases temporales nuevas, no todavía en el volumen existente. Próximo paso: backup SQLite mediante API de backup, integrity_check, actualización del contenedor y alta interactiva del administrador. No publicar ni modificar Nginx.

## Migración de autenticación sobre volumen existente — 2026-11-29 UTC
Evidencia de terminal del propietario: backup SQLite de 24 KiB, integrity_check=ok, permisos 0600 y SHA256 calculado; migración 0002_auth (head) aplicada, contenedor healthy, health HTTP OK, administrador creado interactivamente. No se comparte contraseña ni respaldo en Git. Falló etiquetar imagen anterior: Docker informó No such image para el identificador inspeccionado; no existe rollback de imagen confirmado. Conservar backup y referencia Git anterior, reconstrucción no necesariamente idéntica por dependencias sin lock. Pendiente prueba interactiva de login, comprobar catálogo previo, restauración de prueba, TOTP, auditoría y CRUD. Sin publicación externa.

## H2 — administración inicial
Propietario confirmó acceso por túnel SSH y respondió afirmativamente a la prueba interactiva; catálogo y rutas HTTP previamente verificados. Implementados CRUD de aplicaciones/categorías, orden numérico, iconos, visibilidad, habilitación y confirmación de eliminación. Escrituras POST con autorización admin y CSRF, transacciones SQLite, protección de categorías no vacías. Sin migración nueva. Pruebas de regresión escritas (14 totales esperadas), ejecución pendiente. Errores de formularios inicialmente HTTP 4xx; mejoras UX, etiquetas, auditoría, TOTP y permisos granulares pendientes. No publicar.

## Validación H2 — 2026-11-29 UTC
Evidencia de terminal del propietario, e8f3df8: imagen previa etiquetada home-home:pre-h2 y verificada por inspect; build ARM64 18,9 s. Primer intento de pruebas bloqueado al copiar backups con permisos 0700; se corrigió copiando exclusivamente app, tests, migrations, alembic.ini y pyproject.toml. Resultado 14 passed, 1 warning (Starlette/httpx), 8,66 s. CRUD, autorización y validación aprobados. Disco 65%, 17 GB disponibles; caché Docker 741,1 MB; no se realizó limpieza. Contenedor activo aún en versión auth; siguiente paso backup privado y actualización local, comprobar navegador. Sin cambios Nginx. TOTP, auditoría, etiquetas y errores amigables pendientes.

## Preferencias visuales e integración — 2026-11-29
Propietario confirmó alta de categoría y aplicación desde UI y resolución al habilitarla. Solicitó dashboard compacto inspirado en referencias visuales y contrato para integrar proyectos desarrollados con IA/Codex y monitorear estados. Se documentan VISUAL-DESIGN.md y HOME-CONNECT.md; todavía no implementados. Pendiente confirmar resto de CRUD interactivo, TOTP, auditoría y seguridad antes de publicar.

## Control de ejecución
El propietario requiere evitar desviaciones. Se establece matriz OBJ-01 a OBJ-12, bloque activo B01 y criterios de cierre. Estado verificado hasta ahora: 14 pruebas aprobadas sobre e8f3df8; creación y habilitación en navegador confirmadas. No se afirma validación completa de todas las operaciones visuales. El control es documental, no un bloqueo automático de GitHub. Próxima intervención: implementar B01.1, no replanificar.
