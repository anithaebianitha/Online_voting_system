"""Entry point for the FastAPI backend."""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from database import initialize_candidates
from routes.user_routes import router as user_router
from routes.vote_routes import router as vote_router

app = FastAPI(title="Simple Online Voting System API")

# Allow React development server to call FastAPI.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
def startup_event():
    """Initialize starter data when server starts."""
    initialize_candidates()


@app.get("/")
def read_root():
    return {"message": "Simple Online Voting System backend is running"}


app.include_router(user_router)
app.include_router(vote_router)
