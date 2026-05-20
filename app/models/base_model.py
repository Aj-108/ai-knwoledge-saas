from sqlalchemy import DateTime, UUID, func
from sqlalchemy.orm import Mapped, mapped_column
import uuid
import datetime
from app.db.base import Base


class BaseModel(Base):
    __abstract__ = True

    id: Mapped[uuid.UUID] = mapped_column(default= uuid.uuid4 ,primary_key=True)
    created_at: Mapped[datetime.datetime] = mapped_column(
        DateTime(timezone=True), 
        server_default=func.now()
    )
    
    # Automatically updated by Python/SQLAlchemy whenever the row changes
    updated_at: Mapped[datetime.datetime] = mapped_column(
        DateTime(timezone=True), 
        onupdate=func.now(), 
        server_default=func.now()
    )
    deleted_at: Mapped[datetime.datetime] = mapped_column(DateTime(timezone=True), nullable=True)