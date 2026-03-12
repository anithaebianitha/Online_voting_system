"""Routes for candidate list, casting vote, and viewing results."""

from bson import ObjectId
from fastapi import APIRouter, Header, HTTPException

from auth import decode_access_token
from database import candidates_collection, users_collection, votes_collection
from models import VoteRequest

router = APIRouter()


def get_current_user(authorization: str | None):
    """Extract current user from bearer token."""
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Authorization token missing")

    token = authorization.split(" ", maxsplit=1)[1]
    try:
        payload = decode_access_token(token)
    except ValueError as error:
        raise HTTPException(status_code=401, detail="Invalid token") from error

    user = users_collection.find_one({"email": payload.get("email")})
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user


@router.get("/candidates")
def list_candidates():
    """Return all candidates for voting."""
    candidates = []
    for candidate in candidates_collection.find():
        candidates.append(
            {
                "id": str(candidate["_id"]),
                "name": candidate["name"],
                "party": candidate["party"],
                "vote_count": candidate.get("vote_count", 0),
            }
        )
    return candidates


@router.post("/vote")
def cast_vote(vote: VoteRequest, authorization: str | None = Header(default=None)):
    """Allow a logged-in user to cast exactly one vote."""
    user = get_current_user(authorization)

    if user.get("has_voted"):
        raise HTTPException(status_code=400, detail="You have already voted.")

    if not ObjectId.is_valid(vote.candidate_id):
        raise HTTPException(status_code=400, detail="Invalid candidate id")

    candidate_object_id = ObjectId(vote.candidate_id)
    candidate = candidates_collection.find_one({"_id": candidate_object_id})
    if not candidate:
        raise HTTPException(status_code=404, detail="Candidate not found")

    votes_collection.insert_one(
        {
            "user_id": str(user["_id"]),
            "candidate_id": str(candidate_object_id),
        }
    )
    candidates_collection.update_one(
        {"_id": candidate_object_id}, {"$inc": {"vote_count": 1}}
    )
    users_collection.update_one({"_id": user["_id"]}, {"$set": {"has_voted": True}})

    return {"message": "Vote cast successfully"}


@router.get("/results")
def get_results(authorization: str | None = Header(default=None)):
    """Protected endpoint to show vote count per candidate."""
    _ = get_current_user(authorization)

    results = []
    for candidate in candidates_collection.find():
        results.append(
            {
                "name": candidate["name"],
                "party": candidate["party"],
                "vote_count": candidate.get("vote_count", 0),
            }
        )
    return results
