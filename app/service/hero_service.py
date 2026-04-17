from sqlmodel import Session, select
from app.models.hero import Hero
from app.schemas.hero import HeroCreate, HeroUpdate
from fastapi import HTTPException

def proviprovisional_repository(session: Session, data: any) -> any:
    # La transaccion se controla aca
    try:
        session.add(data)
        session.commit()
        session.refresh(data)
        return data
    
    except Exception:
        session.rollback()
        raise HTTPException(status_code=500, detail="Error al guardar en la base de datos")

def create_hero(session: Session, data: HeroCreate) -> Hero:
    # El servicio recibe la session y los datos ya validados
    hero = Hero.model_validate(data)

    # Creamos y llamamos un metodo para no repetir la logica
    hero_db = proviprovisional_repository(session, hero)

    return hero_db

def get_hero_by_id(session: Session, hero_id: int) -> Hero:
    # session.get genera un SELECT ... LIMIT 1
    hero = session.get(Hero, hero_id)

    if not hero:
        raise HTTPException(status_code=404, detail="Hero not found")
    
    return hero

def list_heroes(session: Session) -> list[Hero]:
    # Construimos una consulta explícita usando SQLModel / SQLAlchemy.
    # select(Hero) indica:
    # "Quiero seleccionar todas las filas de la tabla asociada al modelo Hero".
    statement = select(Hero)

    # session.exec(statement) envía la consulta a la base de datos.
    result= session.exec(statement)

    heroes = result.all()

    return heroes

def update_hero(session: Session, hero_id: int, data:HeroUpdate) -> Hero:
    hero = get_hero_by_id(session, hero_id)

    # Solo se actualizan los campos enviados
    update_data = data.model_dump(exclude_unset=True)

    # Recorremos los datos que llegaron para la actualizacion
    # update_data es un diccionario con pares {nombre_del_campo: nuevo_valor}
    for field, value in update_data.items():
             
        # setattr es una función built-in de Python que permite
        # asignar dinámicamente un atributo a un objeto.
        #
        # Equivale exactamente a hacer:
        # hero.name = "Nuevo nombre"
        # hero.age = 35
        # pero sin hardcodear los campos.
        #
        # Esto nos permite:
        # - actualizar solo los campos enviados
        # - evitar sobrescribir valores que no cambiaron
        # - reutilizar el código para cualquier modelo similar
        setattr(hero, field, value)

    return proviprovisional_repository(session, hero)

def delete_hero(session: Session, hero_id: int) -> None:
    hero = get_hero_by_id(session, hero_id)

    # El servicio decide que el borrado es valido
    session.delete(hero)
    session.commit()