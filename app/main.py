# app/main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routes.auth_routes import router as auth_router
from app.routes.user_routes import router as user_router
from app.core.database import init_db, close_db_connection

def create_app() -> FastAPI:
    app = FastAPI(
        title="FastAPI + MySQL Backend",
        version="1.0.0",
        description="A modular backend using FastAPI, MySQL, SQLAlchemy, JWT."
    )

    # CORS
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],    # change to specific domains in production
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # Include Routers
    app.include_router(auth_router)
    app.include_router(user_router)

    # Startup & Shutdown
    @app.on_event("startup")
    async def startup_db():
        await init_db()
        print("🚀 MySQL database initialized")

    @app.on_event("shutdown")
    async def shutdown_db():
        await close_db_connection()
        print("🛑 MySQL connection closed")

    return app


app = create_app()
