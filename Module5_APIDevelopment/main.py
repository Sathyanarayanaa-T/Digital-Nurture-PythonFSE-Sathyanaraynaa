from fastapi import FastAPI
from Module5_APIDevelopment.routers import users

# Initialize FastAPI instance with rich metadata for OpenAPI documentation
app = FastAPI(
    title="User Management REST Service",
    description="A foundational RESTful API service built with FastAPI implementing User CRUD operations using in-memory state.",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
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
