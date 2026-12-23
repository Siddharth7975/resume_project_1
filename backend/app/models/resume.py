from sqlalchemy import Column, Text, String, Integer, DateTime
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy import func
from app.core.database import Base

class Resume(Base):
    __tablename__ = "resumes"

    id = Column(Integer, primary_key = True, index = True)
    filename = Column(String(255), nullable=False)
    extracted_text = Column(Text, nullable=False)
    profile = Column(JSONB, nullable=False)
    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )
    