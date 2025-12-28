import os
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.models.user import User
from app.models.document import Document
from app.dependencies.auth import get_current_user

router = APIRouter(
    prefix="/users",
    tags=["Users"]
)


@router.delete("/me", status_code=status.HTTP_204_NO_CONTENT)
def delete_own_account(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):


    documents = (
        db.query(Document)      #get all documents of user
        .filter(Document.owner_id == current_user.id)
        .all()
    )

    for document in documents:    #delete each document file from storage
        if os.path.exists(document.file_path):
            os.remove(document.file_path)

    db.delete(current_user)     #delete user from db along with all documents due to cascade
    db.commit()

    return None
