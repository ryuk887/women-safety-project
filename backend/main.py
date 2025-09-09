from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from . import models, schemas, database
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # in production, replace with your frontend domain
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Create DB tables
models.Base.metadata.create_all(bind=database.engine)

# Dependency for DB session
def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Register a new user
@app.post("/users/", response_model=schemas.User)
def create_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    db_user = db.query(models.User).filter(models.User.band_id == user.band_id).first()
    if db_user:
        raise HTTPException(status_code=400, detail="Band already registered")
    new_user = models.User(name=user.name, band_id=user.band_id)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

# Get all users
@app.get("/users/", response_model=list[schemas.User])
def get_users(db: Session = Depends(get_db)):
    return db.query(models.User).all()

# Add new alert
@app.post("/alerts/{band_id}", response_model=schemas.Alert)
def create_alert(band_id: str, alert: schemas.AlertCreate, db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.band_id == band_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    new_alert = models.Alert(**alert.dict(), owner=user)
    db.add(new_alert)
    db.commit()
    db.refresh(new_alert)
    return new_alert

# Get all alerts
@app.get("/alerts/", response_model=list[schemas.Alert])
def get_alerts(db: Session = Depends(get_db)):
    return db.query(models.Alert).order_by(models.Alert.time.desc()).all()

# Get alerts of a specific user
@app.get("/alerts/user/{band_id}", response_model=list[schemas.Alert])
def get_alerts_by_user(band_id: str, db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.band_id == band_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user.alerts
