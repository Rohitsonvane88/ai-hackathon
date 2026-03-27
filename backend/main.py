from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv

# Load environment variables

load_dotenv()

# Import routes

from backend.api.routes import router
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
