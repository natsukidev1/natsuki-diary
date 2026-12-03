from sqlalchemy import Column, Integer, String, Text, TIMESTAMP, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from database_sqlalchemy import Base

class Usuario(Base):
    __tablename__ = "usuarios"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, nullable=False)
    password_hash = Column(String(67), nullable=False)
    creado_en = Column(TIMESTAMP, server_default=func.now())

    entradas = relationship("Entrada", back_populates="usuario")
    estados = relationship("Estado", back_populates="usuario")

class Entrada(Base):
    __tablename__ = "entradas"

    id = Column(Integer, primary_key=True, index=True)
    titulo = Column(String(100), nullable=False)
    contenido = Column(Text, nullable=False)
    fecha = Column(TIMESTAMP, server_default=func.now())
    usuario_id = Column(Integer, ForeignKey("usuarios.id", ondelete="CASCADE"), nullable=False)

    usuario = relationship("Usuario", back_populates="entradas")
    estados = relationship("Estado", secondary="entrada_estado", back_populates="entradas")

class Estado(Base):
    __tablename__ = "estados"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(50), nullable=False)
    color = Column(String(7), nullable=False)
    usuario_id = Column(Integer, ForeignKey("usuarios.id", ondelete="CASCADE"), nullable=False)

    usuario = relationship("Usuario", back_populates="estados")
    entradas = relationship("Entrada", secondary="entrada_estado", back_populates="estados")

class EntradaEstado(Base):
    __tablename__ = "entrada_estado"

    entrada_id = Column(Integer, ForeignKey("entradas.id", ondelete="CASCADE"), primary_key=True)
    estado_id = Column(Integer, ForeignKey("estados.id", ondelete="CASCADE"), primary_key=True)