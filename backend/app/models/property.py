import uuid, enum
from datetime import datetime
from sqlalchemy import String, Float, Integer, DateTime, Enum, Text, JSON, ForeignKey, Boolean
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.dialects.postgresql import UUID
from app.core.database import Base

class PropertyType(str, enum.Enum):
    HOUSE="house"; PLOT="plot"; APARTMENT="apartment"; COMMERCIAL="commercial"
class PropertyPurpose(str, enum.Enum):
    SALE="sale"; RENT="rent"
class PropertyStatus(str, enum.Enum):
    ACTIVE="active"; PENDING="pending"; SOLD="sold"
    RENTED="rented"; INACTIVE="inactive"; UNVERIFIED="unverified"

class Property(Base):
    __tablename__ = "properties"
    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    tenant_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("tenants.id"), index=True)
    title: Mapped[str] = mapped_column(String(255))
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    property_type: Mapped[PropertyType] = mapped_column(Enum(PropertyType))
    purpose: Mapped[PropertyPurpose] = mapped_column(Enum(PropertyPurpose))
    status: Mapped[PropertyStatus] = mapped_column(Enum(PropertyStatus), default=PropertyStatus.UNVERIFIED)
    price: Mapped[float] = mapped_column(Float)
    currency: Mapped[str] = mapped_column(String(10), default="PKR")
    location_city: Mapped[str] = mapped_column(String(100), index=True)
    location_society: Mapped[str | None] = mapped_column(String(255), index=True, nullable=True)
    location_phase: Mapped[str | None] = mapped_column(String(100), nullable=True)
    size_value: Mapped[float | None] = mapped_column(Float, nullable=True)
    size_unit: Mapped[str | None] = mapped_column(String(20), nullable=True)
    bedrooms: Mapped[int | None] = mapped_column(Integer, nullable=True)
    bathrooms: Mapped[int | None] = mapped_column(Integer, nullable=True)
    features: Mapped[dict] = mapped_column(JSON, default=dict)
    images: Mapped[list] = mapped_column(JSON, default=list)
    owner_name: Mapped[str | None] = mapped_column(String(255), nullable=True)
    owner_contact: Mapped[str | None] = mapped_column(String(50), nullable=True)
    last_verified_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    is_price_confirmed: Mapped[bool] = mapped_column(Boolean, default=False)
    is_availability_confirmed: Mapped[bool] = mapped_column(Boolean, default=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=datetime.utcnow)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=datetime.utcnow, onupdate=datetime.utcnow)
