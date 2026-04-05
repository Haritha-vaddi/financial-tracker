from fastapi import FastAPI
from app.database import engine, Base
from app.controllers import user_controller, category_controller, record_controller, analytics_controller
from app.models.user import User
from app.models.category import Category
from app.models.records import Record

# Create tables
Base.metadata.create_all(bind=engine)

# Initialize FastAPI app
app = FastAPI(
    title="Smart Finance Tracker API",
    description="A backend system for managing financial records with analytics",
    version="1.0.0"
)

# Include routers
app.include_router(user_controller.router)
app.include_router(category_controller.router)
app.include_router(record_controller.router)
app.include_router(analytics_controller.router)


@app.get("/")
def read_root():
    """Root endpoint"""
    return {
        "message": "Welcome to Smart Finance Tracker API",
        "version": "1.0.0",
        "docs": "/docs",
        "redoc": "/redoc"
    }


@app.get("/health")
def health_check():
    """Health check endpoint"""
    return {"status": "healthy"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
