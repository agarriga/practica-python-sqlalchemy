from datetime import datetime, timezone
from sqlalchemy import (
    Column,
    Integer,
    String,
    DateTime,
    ForeignKey,
    Text
)
from sqlalchemy.orm import relationship

from app.db import Base

"""

Modelo de datos para la aplicación de gestión de incidencias

Tablas:
- roles: id, nombre
- departamentos: id, nombre
- usuarios: id, nombre, email, password_hash, rol_id (FK), departamento_id (FK)
- incidencias: id, titulo, descripcion, estado, prioridad, fecha_creacion, usuario_id (FK), departamento_id (FK)

"""

class Rol(Base):
    __tablename__ = "roles"

    id = Column(Integer, primary_key=True)
    nombre = Column(String(50), nullable=False, unique=True)

    usuarios = relationship("Usuario", back_populates="rol")

    def __repr__(self):
        return f"Rol(id={self.id}, nombre='{self.nombre}')"
    

class Departamento(Base):
    __tablename__ = "departamentos"

    id = Column(Integer, primary_key=True)
    nombre = Column(String(80), nullable=False, unique=True)

    usuarios = relationship("Usuario", back_populates="departamento")
    incidencias = relationship("Incidencia", back_populates="departamento")

    def __repr__(self):
        return f"Departamento(id={self.id}, nombre='{self.nombre}')"
    

class Usuario(Base):
    __tablename__ = "usuarios"

    id = Column(Integer, primary_key=True)
    nombre = Column(String(100), nullable=False)
    email = Column(String(120), nullable=False, unique=True)
    password_hash = Column(String(255), nullable=False)

    rol_id = Column(Integer, ForeignKey("roles.id"), nullable=False)
    departamento_id = Column(Integer, ForeignKey("departamentos.id"), nullable=False)

    rol = relationship("Rol", back_populates="usuarios")
    departamento = relationship("Departamento", back_populates="usuarios")
    incidencias = relationship("Incidencia", back_populates="usuario")

    def __repr__(self):
        return f"Usuario(id={self.id}, nombre='{self.nombre}', email='{self.email}')"
    

class Incidencia(Base):
    __tablename__ = "incidencias"

    id = Column(Integer, primary_key=True)
    titulo = Column(String(150), nullable=False)
    descripcion = Column(Text, nullable=False)
    estado = Column(String(30), nullable=False, default="abierta")
    prioridad = Column(String(30), nullable=False, default="media")
    fecha_creacion = Column(DateTime, nullable=False, default=lambda: datetime.now(timezone.utc))

    usuario_id = Column(Integer, ForeignKey("usuarios.id"), nullable=False)
    departamento_id = Column(Integer, ForeignKey("departamentos.id"), nullable=False)

    usuario = relationship("Usuario", back_populates="incidencias")
    departamento = relationship("Departamento", back_populates="incidencias")

    def __repr__(self):
        return (
            f"Incidencia(id={self.id}, titulo='{self.titulo}', "
            f"estado='{self.estado}', prioridad='{self.prioridad}', "
            f"fecha_creacion='{self.fecha_creacion}')"
        )