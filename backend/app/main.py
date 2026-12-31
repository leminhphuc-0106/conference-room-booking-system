from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.exceptions import HTTPException, RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

# Database
from app.utils.database import (
    test_database_connection,
    check_tables_exist,
)
from app.database.create_tables import create_tables

# Routers
from app.routers import (
    users,
    roles,
    rooms,
    room_types,
    floors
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

#Cấu hình đường dẫn đến ảnh 
app.mount(
    "/uploads",
    StaticFiles(directory="uploads"),
    name="uploads"
)


# Register routers
routers = [
    roles.router,
    users.router,
    room_types.router,
    rooms.router,
    floors.router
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

#Xử lý các trường hợp lỗi
@app.exception_handler(HTTPException)
async def http_exception_handler(
    request: Request,
    exc: HTTPException
):
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "status": "error",
            "message": str(exc.detail),
            "data": None
        }
    )

@app.exception_handler(RequestValidationError)
async def validation_exception_handler(
    request: Request,
    exc: RequestValidationError
):
    return JSONResponse(
        status_code=422,
        content={
            "status": "error",
            "message": "Validation error",
            "data": exc.errors()
        }
    )