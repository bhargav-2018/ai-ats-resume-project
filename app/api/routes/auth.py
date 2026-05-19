from fastapi import APIRouter, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from app.schemas.auth import (
    UserSignup, UserLogin, TokenResponse, ForgotPassword, ResetPassword, UserResponse
)
from app.services.auth_service import AuthService
from app.services.supabase_service import get_supabase_client
from app.api.dependencies.auth import get_current_user

router = APIRouter()
security = HTTPBearer()

def get_auth_service(supabase=Depends(get_supabase_client)) -> AuthService:
    return AuthService(supabase)

@router.post("/signup", response_model=dict, status_code=201)
def signup(data: UserSignup, auth_service: AuthService = Depends(get_auth_service)):
    return auth_service.signup(data)

@router.post("/login", response_model=TokenResponse)
def login(data: UserLogin, auth_service: AuthService = Depends(get_auth_service)):
    return auth_service.login(data)

@router.post("/logout")
def logout(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    auth_service: AuthService = Depends(get_auth_service)
):
    return auth_service.logout(credentials.credentials)

@router.post("/forgot-password")
def forgot_password(data: ForgotPassword, auth_service: AuthService = Depends(get_auth_service)):
    return auth_service.forgot_password(data)

@router.post("/reset-password")
def reset_password(data: ResetPassword, auth_service: AuthService = Depends(get_auth_service)):
    return auth_service.reset_password(data)

@router.get("/me", response_model=UserResponse)
def get_me(current_user: UserResponse = Depends(get_current_user)):
    return current_user
