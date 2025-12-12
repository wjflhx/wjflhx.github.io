from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .routers import health
from .config import settings

# Create FastAPI app
app = FastAPI(
    title=settings.api_title,
    description=settings.api_description,
    version=settings.api_version
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(health.router, prefix="/api")

@app.on_event("startup")
async def startup_event():
    """Event handler for startup"""
    print(f"Starting {settings.api_title} v{settings.api_version}")

@app.on_event("shutdown")
async def shutdown_event():
    """Event handler for shutdown"""
    print("Shutting down application")
