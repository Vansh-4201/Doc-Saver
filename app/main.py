from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.db.database import Base, engine

from app.models.user import User
from app.models.document import Document

from app.routers.signup import router as signup_router
from app.routers.login import router as login_router
from app.routers.documents import router as documents_router
from app.routers.users import router as users_router


Base.metadata.create_all(bind=engine)


app = FastAPI(title="User Authentication API")


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # dev only
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(signup_router)
app.include_router(login_router)
app.include_router(documents_router)
app.include_router(users_router)
