from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .api.auth_router import auth_router
from .api.todo_router import todo_router
from .api.chat_router import chat_router
from .database import engine
from sqlmodel import SQLModel


def create_app():
    app = FastAPI(title="Todo App API", version="1.0.0")

    # Create database tables on startup
    @app.on_event("startup")
    def on_startup():
        SQLModel.metadata.create_all(engine)

    # Add CORS middleware
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],  # In production, replace with specific frontend origin
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # Include routers
    app.include_router(auth_router, prefix="/auth", tags=["auth"])
    app.include_router(todo_router, prefix="/todos", tags=["todos"])
    app.include_router(chat_router, prefix="/chat", tags=["chat"])

    @app.get("/")
    def read_root():
        return {"message": "Welcome to the Todo App API"}

    return app


app = create_app()


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)