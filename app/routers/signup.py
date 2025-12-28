from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session


from app.db.database import get_db
from app.models.user import User
from app.schemas.user import UserCreate, UserResponse
from app.core.security import hash_password



router = APIRouter(
    prefix="/signup",
    tags=["authentication"])


@router.post("/", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def create_user(user: UserCreate, db: Session = Depends(get_db)):
    
    
    
    
    existing_user = db.query(User).filter(User.email == user.email).first()
    if existing_user: 
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered."
        )
        
        
    hashed_password = hash_password(user.password)
    
    
    new_user = User(
        email=user.email,   
        hashed_password=hashed_password,
    )
    
    
    db.add(new_user)
    db.commit() 
    db.refresh(new_user)
    return new_user
    
    
    