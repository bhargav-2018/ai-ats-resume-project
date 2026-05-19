from supabase import Client
from fastapi import HTTPException, status
from app.schemas.auth import UserSignup, UserLogin, TokenResponse, ForgotPassword, ResetPassword
from app.core.logger import logger

class AuthService:
    def __init__(self, supabase: Client):
        self.supabase = supabase

    def signup(self, data: UserSignup) -> dict:
        try:
            res = self.supabase.auth.sign_up({
                "email": data.email,
                "password": data.password
            })
            return {"message": "User created successfully. Please check email for verification if enabled."}
        except Exception as e:
            logger.error(f"Signup error: {str(e)}")
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))

    def login(self, data: UserLogin) -> TokenResponse:
        try:
            res = self.supabase.auth.sign_in_with_password({
                "email": data.email,
                "password": data.password
            })
            if res.session:
                return TokenResponse(
                    access_token=res.session.access_token,
                    refresh_token=res.session.refresh_token,
                    user_id=res.user.id
                )
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")
        except Exception as e:
            logger.error(f"Login error: {str(e)}")
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail=str(e))

    def logout(self, token: str):
        try:
            # We set the session temporarily to allow sign_out to use the user's token
            self.supabase.auth.set_session(token, "")
            self.supabase.auth.sign_out()
            return {"message": "Logged out successfully"}
        except Exception as e:
            logger.error(f"Logout error: {str(e)}")
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))

    def forgot_password(self, data: ForgotPassword):
        try:
            self.supabase.auth.reset_password_email(data.email)
            return {"message": "Password reset email sent."}
        except Exception as e:
            logger.error(f"Forgot password error: {str(e)}")
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))

    def reset_password(self, data: ResetPassword):
        try:
            self.supabase.auth.set_session(data.access_token, "")
            self.supabase.auth.update_user({"password": data.new_password})
            return {"message": "Password updated successfully."}
        except Exception as e:
            logger.error(f"Reset password error: {str(e)}")
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
