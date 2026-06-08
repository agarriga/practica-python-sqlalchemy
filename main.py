from app.db import crear_tablas
from app.seed import cargar_datos_demo
from app.consultas import (
    listar_usuarios,
    listar_incidencias,
    listar_incidencias_por_departamento
)


def main():
    # Crear las tablas en la base de datos
    crear_tablas()

    # Cargar datos de ejemplo
    cargar_datos_demo()

    # Ejecutar consultas de ejemplo
    listar_usuarios()
    listar_incidencias()
    listar_incidencias_por_departamento("Producción")


if __name__ == "__main__":
    main()