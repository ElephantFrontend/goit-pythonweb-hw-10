from fastapi import FastAPI
from models import Base
from db import engine

from routes.contacts import router as contacts_router
from routes.users import router as users_router
from routes.auth import router as auth_router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Contacts API")

app.include_router(contacts_router)
app.include_router(users_router)
app.include_router(auth_router)
