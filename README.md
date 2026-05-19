# ATS Resume Analytics Backend

This is the backend authentication module for the ATS Resume Analytics project, built using FastAPI and Supabase.

## Features
- User Signup
- User Login (JWT generation)
- Logout
- Password Reset flow
- Get current user profile (JWT verification)

## Tech Stack
- **Framework:** FastAPI
- **Authentication:** Supabase Auth
- **Validation:** Pydantic
- **Configuration:** Pydantic Settings & dotenv

## Setup Instructions

1. **Clone or Download** the repository.
2. **Create a virtual environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
4. **Environment Variables**:
   Copy the `.env.example` file to `.env` and fill in your Supabase credentials.
   ```bash
   cp .env.example .env
   ```
   *You can get the `SUPABASE_URL` and `SUPABASE_KEY` from your Supabase Project Settings > API.*

5. **Run the Application**:
   ```bash
   uvicorn app.main:app --reload
   ```

6. **API Documentation**:
   Once running, visit `http://localhost:8000/docs` to test the endpoints via Swagger UI.

## Project Structure
- `app/main.py`: Application entry point.
- `app/core/`: Configuration, security, and logging.
- `app/api/`: Routers and dependencies.
- `app/schemas/`: Pydantic models for validation.
- `app/services/`: Supabase client and auth business logic.
- `app/tests/`: Pytest tests for authentication.
