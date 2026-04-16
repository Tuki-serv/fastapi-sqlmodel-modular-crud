from sqlmodel import SQLModel, Field
from typing import Optional

class Hero(SQLModel, table=True):
    # ID generado por la base de datos
    id: Optional[int] = Field(default=None, primary_key=True)

    # Datos del negocio
    name: str
    secret_name: str
    age: Optional[int] = None
