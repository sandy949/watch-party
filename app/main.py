from fastapi import FastAPI, HTTPException, status, Depends
from sqlalchemy.orm import Session

from schemas.user import UserCreate, UserOut
from db.session import get_db, Base, engine
from services import user_service

app = FastAPI()

# TEMPORARY: create tables directly from models on startup.
# Fine for local dev; you'll replace this with Alembic migrations
# once the schema needs to change without wiping data.
Base.metadata.create_all(bind=engine)


@app.post("/create_user", response_model=UserOut, status_code=status.HTTP_201_CREATED)
def create_user(user: UserCreate, db: Session = Depends(get_db)):
    try:
        return user_service.create_user(db, user)
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))