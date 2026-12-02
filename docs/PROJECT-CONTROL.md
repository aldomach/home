# Control de alcance y ejecución
Vigente desde 2026-11-29. Git es la fuente de verdad. Los objetivos provienen del propietario; el orden operativo y los criterios de control son decisiones de trabajo, no permiso para ampliar alcance.

## Objetivos y trazabilidad
| ID | Objetivo | Requisitos | Evidencia para aceptación |
|---|---|---|---|
| OBJ-01 | Centralizar aplicaciones | RF01, RF02 | Catálogo, búsqueda y navegación probados |
| OBJ-02 | Dashboard compacto modular | RF06, RF11 | Vista responsive, agrupación, tema y revisión visual del propietario |
| OBJ-03 | Administración sin editar código | RF03, RF07 | CRUD, orden, etiquetas, habilitación y exportación probados |
| OBJ-04 | Seguridad y privacidad | RF04, RF05, RF08 | Pruebas negativas, TOTP, recuperación, auditoría, revisión de proxy |
| OBJ-05 | Independencia de aplicaciones | RF10, RF12 | Caída de Home no impide uso directo; sin credenciales compartidas |
| OBJ-06 | Integración de nuevos proyectos | RF12 | API versionada, aprobación, aislamiento de tokens y ejemplo reproducible |
| OBJ-07 | Monitoreo y métricas | RF10, RF12 | Heartbeat, stale, origen y permisos; checks seguros si se habilitan |
| OBJ-08 | Widgets configurables | RF11 | Agregar, ocultar, ordenar; ausencia de filtración privada |
| OBJ-09 | Persistencia y recuperación | RF09 | Recreación, backup íntegro y restauración aislada verificados |
| OBJ-10 | Documentación reproducible | Requisitos no funcionales | Git actualizado, comandos y evidencia real de cada etapa |
| OBJ-11 | Preservar servicios existentes | Restricciones de despliegue | Sin cambios ajenos, verificación antes/después al publicar |
| OBJ-12 | Bajo consumo y costo incremental cero como objetivo | Requisitos no funcionales | Medición de consumo y revisión de dependencias/costos |

## Reglas obligatorias
1. Leer AGENTS, MASTER, PROJECT-CONTROL, ROADMAP, STATUS y BACKLOG antes de trabajar; revisar la rama actual y los cambios del propietario.
2. ROADMAP contiene exactamente un bloque activo, salvo tareas transversales explícitamente necesarias para ese bloque. No comenzar otro bloque por iniciativa propia. Continuar el activo hasta cumplir sus criterios o documentar un bloqueo real.
3. Antes de cada cambio identificar tarea, objetivos, archivos afectados, criterios y exclusiones. No iniciar una nueva discusión de arquitectura si existe una decisión vigente. No reescribir componentes funcionales sin necesidad demostrada.
4. Ideas nuevas van a una sección de propuestas en BACKLOG, sin implementarse ni cambiar prioridades hasta aprobación del propietario. Una mejora indispensable de seguridad/regresión puede adelantarse si se documenta su motivo y se retorna al bloque activo.
5. Cada commit funcional debe mencionar ID del bloque y objetivos relevantes en mensaje o documentación asociada. Mantener cambios acotados y preservar datos, autenticación y servicios. No tocar otros proyectos.
6. No confundir código escrito, pruebas escritas, pruebas aprobadas, validación visual y despliegue. Para cerrar un bloque: pruebas relevantes y regresión ejecutadas, criterios satisfechos, evidencia con commit y entorno, documentación actualizada, riesgos y rollback cuando corresponda. Si falta algo, mantener abierto.
7. No desplegar en producción ni modificar Nginx, DNS, certificados, firewall, otros contenedores o servicios sin autorización específica. No limpiar Docker globalmente. No publicar inventario privado ni secretos.
8. Si existe un bloqueo, buscar solución dentro del alcance; no abrir tareas laterales como sustituto. Pedir al propietario únicamente la acción que requiera su terminal o decisión. No repetir verificaciones ya confirmadas sin cambio que lo justifique.
9. Al finalizar cada intervención: indicar qué cambió, commit, pruebas reales, bloqueo, estado del bloque activo y único próximo paso. Actualizar STATUS, ROADMAP, BACKLOG y CHANGELOG según corresponda.
10. El propietario puede cambiar alcance/prioridad explícitamente; documentar decisión y conservar trazabilidad. Estas reglas no garantizan cumplimiento automático por todas las herramientas; revisar el PR antes de fusionar.

## Fuera de alcance sin autorización
Reemplazar Monitor Internet, AM Server Suite, Blogger o FreshRSS; SSO global; administración remota de servidores desde Home; ejecución de plugins externos dentro del portal; acceso al socket Docker; agentes invasivos; microservicios o dependencias pagas innecesarias. La telemetría opcional no implica control de los destinos.
