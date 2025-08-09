from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime
import secrets

Base = declarative_base()

class URL(Base):
    __tablename__ = "urls"

    id = Column(Integer, primary_key=True, index=True)
    original_url = Column(String, nullable=False)
    short_key = Column(String(8), unique=True, index=True, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

    @staticmethod
    def generate_short_key(length: int = 6) -> str:
        """Генерирует уникальный короткий ключ"""
        while True:
            key = secrets.token_urlsafe(length)[:length].replace('-', '').replace('_', '')
            if len(key) == length:
                return key