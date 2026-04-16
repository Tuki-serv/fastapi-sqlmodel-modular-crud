from sqlmodel import Session
from app.models.hero import Hero
from app.schemas.hero import HeroCreate
from fastapi import HTTPException

def create_hero(session: Session, data: HeroCreate) -> Hero:
    # El servicio recibe la session y los datos ya validados
    hero = Hero.model_validate(data)

    # La transaccion se controla aca
    try:
        session.add(hero)
        session.commit()
        session.refresh(hero)
        return hero
    except Exception:
        session.rollback()
        raise HTTPException(status_code=500, detail="Error al guardar en la base de datos")