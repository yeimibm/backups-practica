import subprocess

container_name = "backup_chinnook"
backup_local_path = r"C:\Users\yeimi\Downloads\Chinook_PostgreSql.sql"
backup_container_path = "/tmp/Chinook_PostgreSql.sql"

postgres_user = "postgresbackups"
database_name = "postgres"

def run_command(command):
    result = subprocess.run(
        command,
        shell=True,
        capture_output=True,
        text=True
    )

    print(f"\nEjecutando: {command}")

    if result.stdout:
        print(result.stdout)

    if result.stderr:
        print(result.stderr)

    return result.returncode

copy_command = f'docker cp "{backup_local_path}" {container_name}:{backup_container_path}'

restore_command = (
    f'docker exec -i {container_name} '
    f'sh -c "psql -U {postgres_user} -d {database_name} < {backup_container_path}"'
)



if run_command(copy_command) == 0:

   
    if run_command(restore_command) == 0:

        print("Base de datos restaurada correctamente.")

        
        validate_tables = (
            f'docker exec -i {container_name} '
            f'psql -U {postgres_user} -d chinook -c "\\dt"'
        )

        run_command(validate_tables)

        # VALIDACIÓN 2
        validate_data = (
            f'docker exec -i {container_name} '
            f'psql -U {postgres_user} -d chinook '
            f'-c "SELECT COUNT(*) FROM artist;"'
        )

        run_command(validate_data)

    else:
        print("Error al restaurar la base de datos.")

else:
    print("Error al copiar el archivo.")