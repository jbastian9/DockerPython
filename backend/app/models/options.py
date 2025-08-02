import uuid
from datetime import datetime
from sqlalchemy import (
    Column, String, Integer, Boolean, ForeignKey, Text, DateTime
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from app.db import Base

class Option(Base):
    __tablename__ = "options"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    category = Column(String(100), nullable=False)
    value = Column(String(100), nullable=False)
    label = Column(String(255), nullable=True)
    sort_order = Column(Integer, nullable=True)
    active = Column(Boolean, default=True)

    parent_option_id = Column(UUID(as_uuid=True), ForeignKey("options.id"), nullable=True)
    depends_on_category = Column(String(100), nullable=True)
    depends_on_value = Column(String(100), nullable=True)
    visible_if = Column(String(255), nullable=True)

    created_at = Column(DateTime, default=datetime.utcnow)
    created_by = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=True)
    updated_at = Column(DateTime, nullable=True)
    updated_by = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=True)
    deleted_at = Column(DateTime, nullable=True)
    deleted_by = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=True)

    parent_option = relationship("Option", remote_side=[id], backref="child_options")