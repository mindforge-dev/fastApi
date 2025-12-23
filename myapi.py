from fastapi import FastAPI, HTTPException, status, Path
from typing import Optional
from pydantic import BaseModel

app = FastAPI()
users = {1: {"name": "zcoder", "webSite": "www.zcoder.space", "age": 25}}


class User(BaseModel):
    name: str
    webSite: str
    age: int


class UpdateUser(BaseModel):
    name: Optional[str] = None
    webSite: Optional[str] = None
    age: Optional[int] = None


@app.get("/")
def root():
    return {"message": "this is my fast api"}


@app.get("/users/{user_id}")
def get_user(
    user_id: int = Path(..., description="The Id u want to get", gt=0, lt=100)
):
    if user_id not in users:
        raise HTTPException(status_code=404, detail="User Not found")

    return users[user_id]


@app.post("/users/{user_id}", status_code=status.HTTP_200_OK)
def create_user(user_id: int, user: User):
    if user_id in users:
        raise HTTPException(status_code=400, detail="the id with user already exist")
    users[user_id] = user.dict()

    return user
