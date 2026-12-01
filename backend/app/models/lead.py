import uuid, enum
from datetime import datetime
from sqlalchemy import String, Float, Integer, DateTime, Enum, Text, JSON, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.dialects.postgresql import UUID
from app.core.database import Base

class LeadIntent(str, enum.Enum):
    BUY="buy"; SELL="sell"; RENT="rent"; INVEST="invest"; UNKNOWN="unknown"

class LeadStatus(str, enum.Enum):
    NEW="new"; QUALIFYING="qualifying"; QUALIFIED="qualified"
    MATCHING="matching"; VIEWING="viewing"; NEGOTIATING="negotiating"
    CLOSED_WON="closed_won"; CLOSED_LOST="closed_lost"

class LeadSource(str, enum.Enum):
    WHATSAPP="whatsapp"; INSTAGRAM="instagram"; WEBSITE="website"
    CALL="call"; MANUAL="manual"

class Lead(Base):
    __tablename__ = "leads"
    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    tenant_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("tenants.id"), index=True)

    client_name: Mapped[str | None] = mapped_column(String(255), nullable=True)
    client_phone: Mapped[str | None] = mapped_column(String(50), index=True, nullable=True)
    client_email: Mapped[str | None] = mapped_column(String(255), nullable=True)

    intent: Mapped[LeadIntent] = mapped_column(Enum(LeadIntent), default=LeadIntent.UNKNOWN)
    status: Mapped[LeadStatus] = mapped_column(Enum(LeadStatus), default=LeadStatus.NEW)
    source: Mapped[LeadSource] = mapped_column(Enum(LeadSource), default=LeadSource.MANUAL)

    budget_min: Mapped[float | None] = mapped_column(Float, nullable=True)
    budget_max: Mapped[float | None] = mapped_column(Float, nullable=True)
    preferred_location: Mapped[str | None] = mapped_column(String(255), nullable=True)
    property_type: Mapped[str | None] = mapped_column(String(50), nullable=True)
    size_value: Mapped[float | None] = mapped_column(Float, nullable=True)
    size_unit: Mapped[str | None] = mapped_column(String(20), nullable=True)
    preferences: Mapped[dict] = mapped_column(JSON, default=dict)

    qualification_score: Mapped[int] = mapped_column(Integer, default=0)
    notes: Mapped[str | None] = mapped_column(Text, nullable=True)
    is_opted_out: Mapped[bool] = mapped_column(default=False)

    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=datetime.utcnow)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=datetime.utcnow, onupdate=datetime.utcnow)
    last_contacted_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
