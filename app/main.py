from fastapi import FastAPI, HTTPException, status
from schemas.user import UserCreate, UserOut

app = FastAPI()


@app.post("/create_user", response_model=UserOut, status_code=status.HTTP_201_CREATED)
def create_user(user: UserCreate):
    # TEMPORARY: no DB or service layer yet.
    # This proves the schema validation pipeline works end-to-end.
    # Later this line is replaced by a call to user_service.create_user(user).
    return UserOut(id="1", email=user.email)