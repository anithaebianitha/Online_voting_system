# Simple Online Voting System

This project is a beginner-friendly full stack voting application.

## Tech Stack
- Frontend: React.js
- Backend: FastAPI (Python)
- Database: MongoDB
- Auth: JWT token

## Project Structure

```
online-voting-system/
  frontend/
  backend/
```

## Backend Setup

1. Open a terminal:
   ```bash
   cd backend
   ```
2. Create virtual environment (optional but recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Start FastAPI server:
   ```bash
   uvicorn main:app --reload
   ```

Backend will run on `http://localhost:8000`.

## Frontend Setup

1. Open another terminal:
   ```bash
   cd frontend
   ```
2. Install dependencies:
   ```bash
   npm install
   ```
3. Start React app:
   ```bash
   npm start
   ```

Frontend will run on `http://localhost:3000`.

## API Endpoints

- `POST /register` - Register user
- `POST /login` - Login and receive JWT
- `GET /candidates` - List all candidates
- `POST /vote` - Vote once (JWT required)
- `GET /results` - Show vote counts (JWT required)

## Default Candidates

- Candidate A - Party Alpha
- Candidate B - Party Beta
- Candidate C - Party Gamma
