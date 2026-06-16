from fastapi import APIRouter, Depends
from app.services.application_service import ApplicationService
from app.repositories.application_repository import ApplicationRepository
from app.schemas import ApplicationRequest
from sqlalchemy.orm import Session
from app.database import get_db

router = APIRouter()

service = ApplicationService(
    ApplicationRepository()
)

@router.post("/applications")
def create_application(
    request: ApplicationRequest,
    db: Session = Depends(get_db)
):
    return service.create(db, request)

@router.get("/applications/{id}")
def get_application(
    id: int,
    db: Session = Depends(get_db)
):
    return service.get(db, id)

@router.get("/applications")
def list_applications(
    product: str | None = None,
    db: Session = Depends(get_db)
):
    return service.list(db, product)