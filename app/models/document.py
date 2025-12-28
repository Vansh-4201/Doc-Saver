from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship

from app.db.database import Base


class Document(Base):
    __tablename__ = "documents"

    id = Column(Integer, primary_key=True, index=True)

   
    filename = Column(String, nullable=False)  #Original filename

    file_path = Column(String, nullable=False) #storage path

   
    owner_id = Column(                         #storing owner user id
        Integer,
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
        index=True
    )

    owner = relationship(                      #why is this needed?
        "User",
        back_populates="documents"
    )
