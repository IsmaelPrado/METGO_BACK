from fastapi import FastAPI
from app.api.v1 import auth, users
from app.db.database import Base, engine

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Backend Móvil API METGO")

app.include_router(auth.router)
app.include_router(users.router)

@app.get("/")
def root():
    return{"message": "Bienvenido a la API de MetGO"}

