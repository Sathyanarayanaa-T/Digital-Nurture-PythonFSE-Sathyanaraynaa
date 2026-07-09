from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from Module5_APIDevelopment.routers import users

# Metadata tags for Swagger / OpenAPI documentation grouping
tags_metadata = [
    {
        "name": "Users",
        "description": "Operations to register, retrieve, update, and delete user profiles.",
    }
]

# Initialize FastAPI instance with rich metadata for OpenAPI documentation
app = FastAPI(
    title="User Management REST Service",
    description="A foundational RESTful API service built with FastAPI implementing User CRUD operations with database persistence.",
    version="1.0.0",
    openapi_tags=tags_metadata,
    docs_url="/docs",
    redoc_url="/redoc"
)

# Enable CORS (Cross-Origin Resource Sharing) middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register routers
app.include_router(users.router)

@app.get("/", status_code=200)
def health_check():
    """
    Health-check / landing endpoint.
    Returns a basic Hello World status message.
    """
    return {
        "status": "healthy",
        "message": "Hello World - User Management REST API is up and running!"
    }
