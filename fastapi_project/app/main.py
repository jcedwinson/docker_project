from fastapi import FastAPI
from app.database import engine, Base
from app.routers import teacher

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Teacher CRUD API")

app.include_router(teacher.router)

@app.get("/")
def root():
    return {"message": "FastAPI Teacher CRUD Project is running"}

@app.get("/health")
def health_check():
    return {"status": "ok"}
