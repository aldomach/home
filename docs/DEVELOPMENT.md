# Desarrollo local — H1
Estado: prototipo público, no autorizado para producción.
Python 3.12. Desde la raíz del repositorio en Linux/WSL:
```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e '.[test]'
alembic upgrade head
python -m scripts.seed_demo
python -m pytest -q
uvicorn app.main:app --host 127.0.0.1 --port 8095
```
Abrir http://127.0.0.1:8095. Puerto de ejemplo; confirmar disponibilidad. El seed es opcional e incluye solo el blog público.
Docker local (no ejecutar en producción todavía):
```bash
docker compose up --build -d
docker compose exec home python -m scripts.seed_demo
docker compose ps
docker compose logs --tail=50 home
curl -f http://127.0.0.1:8095/healthz
```
Detener sin eliminar datos: docker compose down. No usar down -v si se desea conservar la base. Migraciones automáticas al arrancar el contenedor de desarrollo; procedimiento productivo de backup y rollback aún pendiente.
Pruebas: pytest comprueba catálogo público, filtros, exclusión de privados/administrativos/deshabilitados, URLs inseguras, rutas no implementadas y health. No se han ejecutado en esta sesión. Pendientes: lock de dependencias, auditoría, pruebas visuales, build ARM64/AMD64, autenticación y administración.

H1.1: si no hay acceso DNS a GitHub, ejecutar los comandos en un entorno local con conectividad. La revisión estática no sustituye pytest. Las pruebas incluyen reapertura de SQLite, filtro vacío y escape HTML.

## Evidencia de validación ARM64
Commit 5ec100f: build exitoso, 8 passed, 9 warnings. En arm-dos se requiere sudo para Docker. No se modificaron grupos. Para pruebas: montar el repositorio de solo lectura en /workspace, copiar a /tmp/home-src dentro del contenedor y ejecutar pip install --no-cache-dir '.[test]' y pytest desde esa copia. No publicar puertos durante pytest. Para smoke test local usar Compose con binding 127.0.0.1 y verificar puerto libre antes; sin Nginx. El volumen de desarrollo no es producción.

## Autenticación inicial
Validar en contenedor temporal con base de pruebas; no modificar volumen activo hasta obtener resultados. Alta tras migración: `sudo docker compose exec home python -m scripts.create_user admin --role admin` (contraseña solicitada sin eco, no compartir). Cookies Secure por defecto: para laboratorio HTTP únicamente se puede configurar HOME_INSECURE_LOCAL_COOKIES=1 en un entorno aislado; nunca en producción. Para publicar faltan TOTP, auditoría, recuperación, revisión de proxy, permisos y seguridad. No hay cuentas por defecto.

## Validación de auth
9235551: 11 passed, 1 warning, 5,76 s; build 18,7 s. Antes de actualizar el volumen existente usar sqlite3.Connection.backup desde el contenedor activo, exportar el archivo a un directorio privado ignorado por Git y comprobar PRAGMA integrity_check. Conservar también la imagen anterior para recuperación. No eliminar volúmenes. La migración sobre datos existentes requiere verificación separada.

Antes de una futura reconstrucción, conservar y verificar la imagen activa con una etiqueta exclusiva antes de ejecutar build; si el identificador no es resoluble, detener la actualización hasta definir una alternativa de rollback. En esta actualización el backup fue íntegro pero no se pudo etiquetar la imagen anterior. No se ha probado restauración. El portal usa cookies Secure por defecto; prueba interactiva mediante túnel SSH y navegador local con soporte para Secure en localhost o mediante entorno HTTPS aislado, sin desactivar seguridad en producción.

## H2
Acceder mediante túnel SSH desde el equipo cliente al puerto local 8095. Iniciar sesión y abrir /admin. Crear categoría, crear aplicación inicialmente privada/deshabilitada, editar, habilitar y verificar visibilidad; eliminación requiere confirmación. Categorías ocupadas no se eliminan. Probar con datos ficticios. No hay migración nueva. Ejecutar suite antes de actualizar contenedor; guardar imagen activa antes de build y backup íntegro de SQLite. No publicar.

## Pruebas H2 sin copiar respaldos
No copiar el directorio de trabajo completo al contenedor: backups tiene permisos privados y no debe incluirse en las pruebas. Copiar únicamente app, tests, migrations, alembic.ini y pyproject.toml a /tmp/home-src; instalar .[test] en venv temporal y ejecutar pytest. Resultado e8f3df8: 14 passed, 1 warning, 8,66 s. Imagen previa pre-h2 conservada antes del build; no borrar imágenes ni volúmenes de otros proyectos.
