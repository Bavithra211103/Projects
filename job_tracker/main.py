from fastapi import FastAPI, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from sqlalchemy import func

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
    skip: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db),
):
    query = db.query(Application)
    if status:
        query = query.filter(Application.status == status)
    if company:
        query = query.filter(Application.company.ilike(f"%{company}%"))
    return query.order_by(Application.id).offset(skip).limit(limit).all()


# STATS
@app.get("/applications/stats")
def application_stats(db: Session = Depends(get_db)):
    rows = (
        db.query(Application.status, func.count(Application.id))
        .group_by(Application.status)
        .all()
    )
    return {status: count for status, count in rows}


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