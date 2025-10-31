from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List

app = FastAPI()

class User(BaseModel):
    name: str
    employeed_id: int
    department: str

User_DB : List[User] = []  

@app.get("/users/{employeed_id}")
def get_users(employeed_id: int):
    for  user in User_DB:
        if user.employeed_id == employeed_id:
            return user
    raise HTTPException(status_code=404, detail="User not found")

@app.post("/users")
def add_user(user: User):
    for existing_user in User_DB:
        if existing_user.employeed_id == user.employeed_id:
            raise HTTPException(status_code=400, detail="User with this employeed_id already exists")
    User_DB.append(user)
    return {"message": "User added successfully"}

@app.put("/users/{employeed_id}")
def update_user(employeed_id: int, updated_user: User):
    for index, user in enumerate(User_DB):
        if user.employeed_id == employeed_id:
            User_DB[index] = updated_user
            return {"message": "User updated successfully"}
    raise HTTPException(status_code=404, detail="User not found")

@app.delete("/users/{employeed_id}")
def delete_user(employeed_id: int):       
    for index, user in enumerate(User_DB):
        if user.employeed_id == employeed_id:
            del User_DB[index]
            return {"message": "User deleted successfully"}
    raise HTTPException(status_code=404, detail="User not found")