import uuid
from datetime import datetime

from sqlalchemy import (
    Boolean,
    Column,
    DateTime,
    Float,
    ForeignKey,
    Index,
    Integer,
    String,
    Text,
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship

from src.database import Base
from src.models.types.movie_status_type import MovieStatus


class MovieEntity(Base):
    __tablename__ = "movies"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False, index=True)
    title = Column(String(255), nullable=False)
    genre = Column(String(100), nullable=True, index=True)
    director = Column(String(255), nullable=True)
    year = Column(Integer, nullable=True)
    description = Column(Text, nullable=True)
    status = Column(String(50), nullable=False, default=MovieStatus.WANT_TO_WATCH.value)
    rating = Column(Float, nullable=True)
    is_deleted = Column(Boolean, default=False, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False, index=True)
    updated_at = Column(
        DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False
    )

    user = relationship("UserEntity", backref="movies")

    __table_args__ = (
        Index("idx_movies_user_status", "user_id", "status"),
        Index("idx_movies_user_created", "user_id", "created_at"),
        Index("idx_movies_genre", "genre"),
        Index("idx_movies_created_at", "created_at"),
    )

