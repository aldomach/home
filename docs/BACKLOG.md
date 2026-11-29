# Pendientes y hoja de ruta
- [x] H0: definir dominio y repositorio, independencia y arquitectura propuesta.
- [ ] H0: revisar especificación, licencia y decisiones pendientes.
- [ ] H1: estructura Python, configuración, migraciones, interfaz, categorías y búsqueda; pruebas básicas. Catálogo no público por defecto.
- [ ] H2: CRUD de aplicaciones y categorías, etiquetas, orden, ocultación; administración protegida desde el primer momento.
- [ ] H3: completar sesiones, roles, TOTP, auditoría y pruebas negativas de exposición; bloquear publicación hasta aprobar.
- [ ] H4: temas, favoritos, vistas, exportación/importación autorizada.
- [ ] H5: Docker ARM64/AMD64, documentación Nginx, HTTPS, persistencia, backup/restauración y rollback. Validar servicios existentes.
- [ ] H6: pruebas funcionales y seguridad, restauración comprobada, documentación reproducible, versión 1.0.0.
- [ ] H7: evaluar monitoreo de disponibilidad, notificaciones y estadísticas opcionales; no duplicar motores externos.
Cada tarea se cierra con evidencia verificable. Usar Issues para trabajos concretos cuando sea útil y enlazar los commits/PR.

## H1 — seguimiento
- [x] Esqueleto, modelos, migración inicial, catálogo público y filtros, CSS responsive, tema, Docker y pruebas escritas.
- [ ] Ejecutar pruebas y corregir fallos; probar navegador, persistencia y builds.
- [ ] Lock de dependencias; etiquetas, orden configurado y componentes visuales definitivos.
- [ ] Revisar PR y fusionar solo tras validación.

- [x] H1.1: revisión estática y nuevas pruebas de regresión escritas.
- [x] H1.1: obtener ejecución real de pytest y verificar sus resultados.

- [x] Build ARM64 y ocho pruebas aprobadas en commit 5ec100f.
- [x] Clon SSH dedicado y comprobación inicial de puerto.
- [x] Revalidar corrección de advertencia Alembic.
- [ ] Evaluar advertencia Starlette/httpx.
- [ ] Smoke test de Compose y persistencia tras recrear; revisión visual.

- [x] Smoke test inicial: arranque Docker, health HTTP y catálogo público con blog.
- [x] Recreación del contenedor sin eliminar volumen.
- [x] Confirmar catálogo persistente después de recrear y estado healthy.

- [ ] Implementar autenticación antes de habilitar CRUD administrativo; pruebas negativas obligatorias.

- [x] Escribir base auth, migración y pruebas de roles, CSRF, límites y revocación.
- [ ] Ejecutar suite en ARM64 y verificar migración desde 0001; backup antes de actualizar volumen.
- [ ] TOTP, auditoría, gestión de usuarios y recuperación, CRUD y revisión de proxy/rate limit.

- [x] Suite de 11 pruebas aprobada en ARM64 (9235551).
- [x] Backup íntegro, migración del volumen existente y alta interactiva de administrador.
- [x] Prueba interactiva de login y catálogo persistente tras migración, confirmados por propietario.
- [ ] Verificar restauración y estrategia de imagen previa; etiquetado anterior fallido.

- [x] H2: implementar CRUD inicial con validación, confirmación, roles y CSRF.
- [x] Ejecutar 14 pruebas previstas en ARM64 (e8f3df8).
- [ ] Actualizar contenedor y validar panel en navegador.
- [ ] Etiquetas, auditoría, errores de formulario amigables, permisos granulares.

- [x] Etiqueta de imagen anterior pre-h2 verificada; restauración real pendiente.

## Dashboard y Home Connect
- [x] Registrar dirección visual y propuesta de contrato de integración.
- [x] Alta de categoría/aplicación y habilitación confirmadas por propietario.
- [ ] Mejorar administración: toggle visible, aviso al guardar deshabilitado, vista previa, confirmaciones y errores amigables.
- [ ] Dashboard compacto responsive, vistas configurables y widgets autorizados.
- [ ] Home Connect v1: registro con aprobación, tokens por servicio, scopes y revocación, heartbeat y estado stale, pruebas de aislamiento.
- [ ] Adaptadores de checks con mitigación SSRF, métricas e histórico, SDK y ejemplos para Codex/IA, eventos opcionales.

## Control de prioridades
El orden operativo vigente está en ROADMAP.md; esta lista conserva requisitos y pendientes históricos. Ideas nuevas: registrar aquí como propuestas sin ejecutar ni cambiar el bloque activo sin aprobación. No cerrar tareas sin evidencia. B01.1 es el próximo trabajo.
