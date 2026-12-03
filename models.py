from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime, timezone
from database import Base

class URLItem(Base):
    __tablename__ = "urls"
    id = Column(Integer, primary_key=True, index=True)

    original_url = Column(String, nullable=False, index=True)

    short_code = Column(String, nullable=False, unique=True, index=True)

    clicks = Column(Integer, default=0)

    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))