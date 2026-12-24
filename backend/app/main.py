from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# Database
from app.utils.database import (
    test_database_connection,
    check_tables_exist,
)
from app.database.create_tables import create_tables

# Routers
from app.routers import (
    users,
    roles
)


# Application lifespan
@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    print("Starting Meeting Room Booking API...")

    #Kiểm tra database
    test_database_connection()
    create_tables()
    check_tables_exist()
    print("Application started successfully!")

    yield

    # Shutdown
    print("Shutting down Meeting Room Booking API...")


# Initialize FastAPI
app = FastAPI(
    title="Meeting Room Booking API",
    description="Backend API for meeting room booking management",
    version="1.0.0",
    lifespan=lifespan,
)


# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://localhost:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Register routers
routers = [
    roles.router,
    users.router
]

for router in routers:
    app.include_router(router, prefix="/api")


# Root endpoint
@app.get("/", tags=["Health"])
def root():
    return {
        "message": "Meeting Room Booking API is running"
    }


# Health check
@app.get("/health", tags=["Health"])
def health_check():
    return {
        "status": "healthy"
    }
