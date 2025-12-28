from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.models.user import User
from app.schemas.user import UserLogin, TokenResponse
from app.core.security import verify_password, create_access_token

router = APIRouter(
    prefix="/login",
    tags=["Authentication"]
)


@router.post("/", response_model=TokenResponse)
def login_user(user: UserLogin, db: Session = Depends(get_db)):

    db_user = db.query(User).filter(User.email == user.email).first()
    if not db_user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )




    if not verify_password(user.password, db_user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )

    
    
    
    
    
    access_token = create_access_token(
        data={"sub": str(db_user.id)}
    )




    return {
        "access_token": access_token,
        "token_type": "bearer"
    }
