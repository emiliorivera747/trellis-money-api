from sqlalchemy import String, text
from sqlalchemy.dialects.postgresql import TIMESTAMP
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class HouseholdMember(Base):
    """Mirrors the Drizzle 'HouseholdMember' table in household.ts"""

    __tablename__ = "HouseholdMember"

    household_member_id: Mapped[str] = mapped_column("household_member_id", String, primary_key=True)
    email: Mapped[str | None] = mapped_column("email", String, nullable=True)
    full_name: Mapped[str] = mapped_column("full_name", String, nullable=False)
    role: Mapped[str] = mapped_column("role", String, nullable=False, server_default=text("'MEMBER'"))
    household_id: Mapped[str] = mapped_column("household_id", String, nullable=False)
    user_id: Mapped[str | None] = mapped_column("user_id", String, nullable=True)
    created_at: Mapped[str] = mapped_column(
        "created_at", TIMESTAMP(timezone=True), server_default=text("CURRENT_TIMESTAMP"), nullable=False
    )
    updated_at: Mapped[str | None] = mapped_column("updated_at", TIMESTAMP(timezone=True), nullable=True)
