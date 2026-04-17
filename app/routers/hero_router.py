from fastapi import APIRouter

from database import SessionDep
from app.schemas.hero import HeroCreate, HeroResponse, HeroUpdate
from app.service.hero_service import (
    create_hero,
    get_hero_by_id,
    list_heroes,
    update_hero,
    delete_hero
)

router = APIRouter(prefix="/heroes", tags=["heroes"])

@router.post("/", response_model=HeroResponse)
def create(hero: HeroCreate, session: SessionDep):
    # El endpoint solo delega
    return create_hero(session, hero)

@router.get("/", response_model= list[HeroResponse])
def list_all(session: SessionDep):
    return list_heroes(session)

@router.get("/{hero_id}", response_model=HeroResponse)
def get_by_id(hero_id: int, session: SessionDep):
    return get_hero_by_id(session, hero_id)

@router.patch("/{hero_id}", response_model=HeroResponse)
def update(hero_id: int, hero: HeroUpdate, session: SessionDep):
    return update_hero(session,hero_id,hero)

@router.delete("/{hero_id}", status_code=204)
def delete(hero_id: int, session: SessionDep):
    delete_hero(session, hero_id)