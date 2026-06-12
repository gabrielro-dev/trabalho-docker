from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

#Modelo de usuário
class User(BaseModel):
    id: int
    name: str
    email: str

#"Banco de dados" em memória
users_db = []

@app.post("/users")
def create_user(user: User):
    users_db.append(user)
    return {"message": "Usuário criado com sucesso", "user": user}

@app.get("/users/{user_id}")
def get_user(user_id: int):
    for user in users_db:
        if user.id == user_id:
            return user
    return {"error": "Usuário não encontrado"}

@app.get("/users")
def list_users():
    return users_db

