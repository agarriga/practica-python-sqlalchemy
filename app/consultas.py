from sqlalchemy import select
from app.db import obtener_sesion
from app.models import Usuario, Incidencia, Departamento

"""

Consultas de ejemplo para la aplicación de gestión de incidencias

- listar_usuarios(): Muestra todos los usuarios con su rol y departamento
- listar_incidencias(): Muestra todas las incidencias con detalles
- listar_incidencias_por_departamento(departamento_nombre): Muestra incidencias filtradas por nombre de departamento

"""

def listar_usuarios():
    session = obtener_sesion()

    try:
        # Ejecutar la consulta y obtener los resultados como objetos Usuario
        usuarios = session.execute(select(Usuario)).scalars().all()

        print("\nUSUARIOS")
        print("-" * 40)

        for usuario in usuarios:
            print(
                f"{usuario.id} | {usuario.nombre} | "
                f"{usuario.email} | {usuario.rol.nombre} | "
                f"{usuario.departamento.nombre}"
            )
        
    finally:
        session.close()
    

def listar_incidencias():
    session = obtener_sesion()

    try:
        # Ejecutar la consulta y obtener los resultados como objetos Incidencia
        incidencias = session.execute(select(Incidencia)).scalars().all()

        print("\nINCIDENCIAS")
        print("-" * 40)

        for incidencia in incidencias:
            print(
                f"{incidencia.id} | {incidencia.titulo} | "
                f"{incidencia.estado} | {incidencia.prioridad} | "
                f"{incidencia.departamento.nombre} | "
                f"{incidencia.fecha_creacion} | "
                f"{incidencia.usuario.nombre}"
            )
        
    finally:
        session.close()


def listar_incidencias_por_departamento(nombre_departamento):
    session = obtener_sesion()

    try:
        # Ejecutar la consulta con filtro por nombre de departamento
        consulta = (
            select(Incidencia)
            .join(Departamento)
            .where(Departamento.nombre == nombre_departamento)
        )

        # Obtener resultados como objetos Incidencia
        incidencias = session.execute(consulta).scalars().all()

        print(f"\nINCIDENCIAS EN DEPARTAMENTO: {nombre_departamento}")
        print("-" * 40)

        for incidencia in incidencias:
            print(
                f"{incidencia.id} | {incidencia.titulo} | "
                f"{incidencia.estado} | {incidencia.prioridad}"
            )
        
    finally:
        session.close()