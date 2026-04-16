from fastapi import APIRouter

from database import SessionDep
from app.schemas.hero import HeroCreate
from app.service.hero_service import create_hero

router = APIRouter(prefix="/heroes", tags=["heroes"])

@router.post("/")
def create(hero: HeroCreate, session: SessionDep):
    # El endpoint solo delega
    return create_hero(session, hero)