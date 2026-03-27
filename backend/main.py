from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
import logging

# Load environment variables

load_dotenv()

# Import routes

from backend.api.routes import router
from backend.api import routes as api_routes
from backend.api.schedules import router as schedules_router

# Initialize FastAPI app

app = FastAPI(
    title="AI Maintenance Scheduling Assistant",
    description="Predictive maintenance + RAG-based assistant",
    version="1.0.0"
)

# Enable CORS (for frontend integration)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # For hackathon (restrict in production)
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include API routes

app.include_router(router)
app.include_router(schedules_router)


@app.on_event("startup")
def warmup_rag_on_startup():
    try:
        api_routes.get_rag()
    except Exception as e:
        # Keep API available even if warmup fails; /chat will return detailed error text.
        logging.warning("RAG warmup failed on startup: %s", str(e))

# Health check endpoint

@app.get("/")
def root():
    return {
        "message": "AI Maintenance Assistant is running 🚀"
    }

@app.get("/health")
def health():
    return {
        "status": "ok"
    }
