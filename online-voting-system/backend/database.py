"""Database connection and helper utilities for MongoDB."""

from pymongo import MongoClient

# Update this URL if your MongoDB is hosted somewhere else.
MONGO_URL = "mongodb://localhost:27017"
DB_NAME = "online_voting_system"

client = MongoClient(MONGO_URL)
db = client[DB_NAME]

users_collection = db["users"]
candidates_collection = db["candidates"]
votes_collection = db["votes"]


def initialize_candidates() -> None:
    """Insert starter candidates only if collection is empty."""
    if candidates_collection.count_documents({}) == 0:
        candidates_collection.insert_many(
            [
                {"name": "Candidate A", "party": "Party Alpha", "vote_count": 0},
                {"name": "Candidate B", "party": "Party Beta", "vote_count": 0},
                {"name": "Candidate C", "party": "Party Gamma", "vote_count": 0},
            ]
        )
