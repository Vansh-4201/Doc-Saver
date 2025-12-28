from pydantic import BaseModel
from datetime import datetime



class DocumentBase(BaseModel):
    filename: str



class DocumentCreateResponse(DocumentBase):
    id: int
    owner_id: int

    class Config:
        orm_mode = True

class DocumentList(DocumentBase):
    id: int

    class Config:
        orm_mode = True



class DocumentDetail(DocumentBase):
    id: int
    owner_id: int

    class Config:
        orm_mode = True
