from sqlalchemy import Column, Integer, String, Float, DateTime
from datetime import datetime
from .database import Base


class RequestLog(Base):
    __tablename__ = "request_logs"

    id = Column(Integer, primary_key=True, index=True)
    request = Column(String)
    response = Column(String)
    time_taken = Column(Float)
    created_at = Column(DateTime, default=datetime.utcnow)
