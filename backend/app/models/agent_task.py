"""
AgentTask — work items the AI creates for the human agent.
Examples: "Verify price of DHA Phase 6 property", "Call owner back",
"Review 3 matches before sending to client".

Key design rule: AI creates these, but the human agent closes them.
The AI never marks its own task complete — that's a human action.
"""
import uuid, enum
from datetime import datetime
from sqlalchemy import String, DateTime, Enum, Text, JSON, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.dialects.postgresql import UUID
from app.core.database import Base


class TaskType(str, enum.Enum):
    VERIFY_AVAILABILITY = "verify_availability"
    VERIFY_PRICE        = "verify_price"
    ARRANGE_VIEWING     = "arrange_viewing"
    FOLLOW_UP_CLIENT    = "follow_up_client"
    CALL_OWNER          = "call_owner"
    GENERAL             = "general"


class TaskStatus(str, enum.Enum):
    OPEN        = "open"
    IN_PROGRESS = "in_progress"
    COMPLETED   = "completed"
    BLOCKED     = "blocked"     # waiting on owner/client
    CANCELLED   = "cancelled"


class TaskPriority(str, enum.Enum):
    LOW    = "low"
    NORMAL = "normal"
    HIGH   = "high"
    URGENT = "urgent"


class AgentTask(Base):
    __tablename__ = "agent_tasks"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=uuid.uuid4
    )
    tenant_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("tenants.id"), index=True
    )

    # What needs doing
    type: Mapped[TaskType] = mapped_column(Enum(TaskType), index=True)
    priority: Mapped[TaskPriority] = mapped_column(
        Enum(TaskPriority), default=TaskPriority.NORMAL
    )
    status: Mapped[TaskStatus] = mapped_column(
        Enum(TaskStatus), default=TaskStatus.OPEN, index=True
    )
    title: Mapped[str] = mapped_column(String(255))
    instructions: Mapped[str | None] = mapped_column(Text, nullable=True)

    # Who it's for and what it relates to
    assigned_to_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("users.id"), index=True
    )
    lead_id: Mapped[uuid.UUID | None] = mapped_column(
        UUID(as_uuid=True), ForeignKey("leads.id"), nullable=True
    )
    property_id: Mapped[uuid.UUID | None] = mapped_column(
        UUID(as_uuid=True), ForeignKey("properties.id"), nullable=True
    )
    approval_id: Mapped[uuid.UUID | None] = mapped_column(
        UUID(as_uuid=True), ForeignKey("approvals.id"), nullable=True
    )

    # Result of doing the task (agent fills this in when closing)
    result_payload: Mapped[dict] = mapped_column(JSON, default=dict)

    # Timing
    due_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True), nullable=True
    )
    completed_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True), nullable=True
    )

    # Provenance — was this created by the AI or by a human?
    created_by_type: Mapped[str] = mapped_column(String(20), default="ai")  # "ai" | "user"
    created_by_id: Mapped[uuid.UUID | None] = mapped_column(
        UUID(as_uuid=True), ForeignKey("users.id"), nullable=True
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=datetime.utcnow
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=datetime.utcnow, onupdate=datetime.utcnow
    )
