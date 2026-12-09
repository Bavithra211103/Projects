from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

from database import Base, engine, get_db
from models import Application
from schemas import ApplicationCreate, ApplicationUpdate, ApplicationOut

Base.metadata.create_all(bind=engine)  # creates the table if it doesn't exist

app = FastAPI(title="Job Application Tracker")


# CREATE
@app.post("/applications", response_model=ApplicationOut, status_code=201)
def create_application(data: ApplicationCreate, db: Session = Depends(get_db)):
    obj = Application(**data.model_dump())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj


# READ (all, with optional filters)
@app.get("/applications", response_model=list[ApplicationOut])
def list_applications(
    status: str | None = None,
    company: str | None = None,
    db: Session = Depends(get_db),
):
    query = db.query(Application)
    if status:
        query = query.filter(Application.status == status)
    if company:
        query = query.filter(Application.company.ilike(f"%{company}%"))
    return query.order_by(Application.id).all()


# READ (one)
@app.get("/applications/{app_id}", response_model=ApplicationOut)
def get_application(app_id: int, db: Session = Depends(get_db)):
    obj = db.get(Application, app_id)
    if not obj:
        raise HTTPException(404, "Application not found")
    return obj


# UPDATE
@app.put("/applications/{app_id}", response_model=ApplicationOut)
def update_application(app_id: int, data: ApplicationUpdate, db: Session = Depends(get_db)):
    obj = db.get(Application, app_id)
    if not obj:
        raise HTTPException(404, "Application not found")
    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(obj, field, value)
    db.commit()
    db.refresh(obj)
    return obj


# DELETE
@app.delete("/applications/{app_id}", status_code=204)
def delete_application(app_id: int, db: Session = Depends(get_db)):
    obj = db.get(Application, app_id)
    if not obj:
        raise HTTPException(404, "Application not found")
    db.delete(obj)
    db.commit()