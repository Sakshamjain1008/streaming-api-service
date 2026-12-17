
from sqlalchemy import Column, Integer, Text, Float, DateTime
from sqlalchemy.sql import func

from app.core.database import Base


class Generation(Base):
    __tablename__ = "generations"

    id = Column(Integer, primary_key=True, index=True)

    prompt = Column(Text, nullable=False)

    response = Column(Text, nullable=False)

    max_tokens = Column(Integer, nullable=False)

    temperature = Column(Float, nullable=False)

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )
