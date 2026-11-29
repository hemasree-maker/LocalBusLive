from fastapi import FastAPI

app = FastAPI(
    title="LocalBus Live API",
    description="Live local bus tracking and arrival information",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "project": "LocalBus Live",
        "status": "running",
        "message": "Backend API is working successfully"
    }

@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "LocalBus Live Backend"
    }
