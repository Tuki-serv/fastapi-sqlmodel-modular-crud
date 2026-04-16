from typing import Optional
from sqlmodel import SQLModel

class HeroCreate(SQLModel):
    # Datos llegados desde el request
    name: str
    secret_name: str
    age: Optional[int] = None
