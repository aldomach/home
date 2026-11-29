# Instrucciones de trabajo
Antes de trabajar, leer README.md, docs/MASTER.md, docs/STATUS.md, docs/BACKLOG.md y docs/DECISIONS.md. Git es la fuente de verdad.
- Mantener el proyecto independiente; no modificar otros repositorios ni servicios del VPS.
- No introducir secretos, inventario privado, URLs internas reales, datos de producción, bases de datos o respaldos en este repositorio público.
- Aplicar autorización del lado servidor; no desplegar funciones privadas sin pruebas de no exposición.
- Usar cambios pequeños, commits descriptivos y ramas/PR para cambios de código cuando corresponda. No hacer force push.
- Actualizar STATUS, BACKLOG y CHANGELOG junto con los cambios pertinentes. Registrar decisiones nuevas en DECISIONS.
- Documentar comandos reproducibles, verificaciones, resultados reales, limitaciones y reversión. No afirmar pruebas no ejecutadas.
- No desplegar ni modificar infraestructura sin aprobación específica. No iniciar automatizaciones de despliegue sin autorización.
- Mantener compatibilidad ARM64 y AMD64. Revisar seguridad y persistencia antes de cada publicación.

- Consultar docs/VISUAL-DESIGN.md y docs/HOME-CONNECT.md al desarrollar dashboard o integraciones. Mantener API versionada, SDK opcional, autorización por servicio y aprobación administrativa del catálogo. No exigir que otras apps dependan de Home ni ejecutar plugins externos dentro del portal.

## Control de objetivos obligatorio
Leer [docs/PROJECT-CONTROL.md](docs/PROJECT-CONTROL.md) y [docs/ROADMAP.md](docs/ROADMAP.md) antes de editar. La hoja de ruta operativa determina el único bloque activo; no iniciar otro sin cerrar el actual o registrar bloqueo y autorización de cambio. Vincular cambios con IDs OBJ/B, no ampliar alcance por iniciativa propia, y registrar ideas en backlog sin ejecutarlas. Al cerrar, exigir evidencia real de pruebas y criterios; actualizar estado y próximo paso. El usuario no debe repetir objetivos ya documentados. Priorizar implementación sobre nuevas propuestas.
