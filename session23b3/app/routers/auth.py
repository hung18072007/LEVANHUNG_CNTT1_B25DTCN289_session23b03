from fastapi import APIRouter, HTTPException, status
from app.core.security import create_access_token
from app.db.mock_data import USERS
from app.schemas.auth import LoginRequest, TokenResponse

router = APIRouter(prefix="/auth", tags=["Auth"])

@router.post("/login", response_model=TokenResponse)
def login(login_data: LoginRequest):
    user = USERS.get(login_data.username)
    
    if not user or user["password"] != login_data.password:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
        )

    if not user["is_active"]:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Account is locked",
        )

    token = create_access_token(
        data={"sub": user["username"], "role": user["role"]}
    )
    return {"access_token": token, "token_type": "bearer"}
