import uuid, enum
from datetime import datetime
from sqlalchemy import String, DateTime, Enum, Text, JSON, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.dialects.postgresql import UUID
from app.core.database import Base

class ApprovalType(str, enum.Enum):
    SEND_PROPERTY_OPTIONS="send_property_options"
    SEND_VOICE_REPLY="send_voice_reply"
    BOOK_VISIT="book_visit"
    SEND_NEGOTIATION="send_negotiation"
    CLOSE_DEAL="close_deal"

class ApprovalStatus(str, enum.Enum):
    PENDING="pending"; APPROVED="approved"; REJECTED="rejected"; EDITED="edited"

class Approval(Base):
    __tablename__ = "approvals"
    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    tenant_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("tenants.id"), index=True)
    type: Mapped[ApprovalType] = mapped_column(Enum(ApprovalType), index=True)
    status: Mapped[ApprovalStatus] = mapped_column(Enum(ApprovalStatus), default=ApprovalStatus.PENDING, index=True)
    lead_id: Mapped[uuid.UUID | None] = mapped_column(UUID(as_uuid=True), ForeignKey("leads.id"), nullable=True)
    property_id: Mapped[uuid.UUID | None] = mapped_column(UUID(as_uuid=True), ForeignKey("properties.id"), nullable=True)
    conversation_id: Mapped[uuid.UUID | None] = mapped_column(UUID(as_uuid=True), ForeignKey("conversations.id"), nullable=True)
    title: Mapped[str] = mapped_column(String(255))
    proposed_payload: Mapped[dict] = mapped_column(JSON)
    final_payload: Mapped[dict | None] = mapped_column(JSON, nullable=True)
    reviewed_by_id: Mapped[uuid.UUID | None] = mapped_column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=True)
    reviewed_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    review_note: Mapped[str | None] = mapped_column(Text, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=datetime.utcnow)
