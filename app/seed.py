from app.db import obtener_sesion
from app.models import Rol, Departamento, Usuario, Incidencia


def cargar_datos_demo():
    session = obtener_sesion()

    # Verificar si ya existen datos para evitar duplicados
    try:
        if (
            session.query(Rol).count() > 0
            or session.query(Departamento).count() > 0
            or session.query(Usuario).count() > 0
            or session.query(Incidencia).count() > 0
        ):
            print("Los datos demo ya existen. No se insertan duplicados.")
            return
        
        # Crear roles
        admin = Rol(nombre="Administrador")
        tecnico = Rol(nombre="Técnico")
        operario = Rol(nombre="Operario")
        laboratorio = Rol(nombre="Laboratorio")

        # Crear departamentos
        dep_lab = Departamento(nombre="Laboratorio")
        dep_prod = Departamento(nombre="Producción")
        dep_mant = Departamento(nombre="Mantenimiento")
        dep_admin = Departamento(nombre="Administración")

        session.add_all([ # Agregar roles y departamentos a la sesión
            admin, tecnico, operario, laboratorio,
            dep_lab, dep_prod, dep_mant, dep_admin
        ])
        session.flush() # Para obtener los IDs generados

        # Crear usuarios
        usuario_admin = Usuario(
            nombre="Administrador Demo",
            email="admin@queseria.local",
            password_hash="hash_demo",
            rol=admin,
            departamento=dep_admin
        )

        usuario_lab = Usuario(
            nombre="Usuario Laboratorio",
            email="laboratorio@queseria.local",
            password_hash="hash_demo",
            rol=laboratorio,
            departamento=dep_lab
        )

        usuario_prod = Usuario(
            nombre="Usuario Producción",
            email="produccion@queseria.local",
            password_hash="hash_demo",
            rol=operario,
            departamento=dep_prod
        )

        session.add_all([usuario_admin, usuario_lab, usuario_prod]) # Agregar usuarios a la sesión
        session.flush() # Para obtener los IDs generados

        # Crear incidencias
        incidencia1 = Incidencia(
            titulo="Lectura incorrecta de temperatura",
            descripcion="Una máquina de producción registra una temperatura fuera de rango.",
            estado="abierta",
            prioridad="alta",
            usuario=usuario_prod,
            departamento=dep_prod
        )

        incidencia2 = Incidencia(
            titulo="Revisión de muestra de laboratorio",
            descripcion="Pendiente registrar resultado de análisis de muestra.",
            estado="en proceso",
            prioridad="media",
            usuario=usuario_lab,
            departamento=dep_lab
        )

        session.add_all([incidencia1, incidencia2]) # Agregar incidencias a la sesión

        session.commit() # Confirmar la transacción
        print("Datos demo insertados correctamente.")

    except Exception as error:
        session.rollback() # Revertir la transacción en caso de error
        print(f"Error al insertar datos demo: {error}")

    finally:
        session.close() # Cerrar la sesión
