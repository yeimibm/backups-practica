## Restauración de la Base de Datos Chinook en PostgreSQL mediante Docker

Se creó un contenedor PostgreSQL mediante Docker Compose pueden utilizar de guia el docker-compose.yml para realizar la practica 



### Persistencia

La persistencia permite conservar los datos aun cuando el contenedor sea detenido o reiniciado mediante el uso de volúmenes Docker.

### Recuperación de Datos

La recuperación consiste en restaurar la información desde un respaldo para reconstruir la base de datos en caso de pérdida o corrupción.

## Levantar el Contenedor

```bash
docker compose up -d
```

Verificar:

```bash
docker ps
```
---

## Restauración Manual

Copiar el archivo SQL:

```bash
docker cp backups/Chinook_PostgreSql.sql backup_adminTI_postgres:/tmp/Chinook_PostgreSql.sql
```

Ingresar al contenedor:

```bash
docker exec -it backup_adminTI_postgres sh
```

Ejecutar restauración:

```bash
psql -U postgresbackups -d postgres < /tmp/Chinook_PostgreSql.sql
```

---

## Restauración Automática con Python

Ejecutar:

```bash
python restore_backup.py
```

El script realiza:

1. Copia del archivo SQL al contenedor.
2. Ejecución del restore.
3. Validación de tablas.
4. Validación de datos.

