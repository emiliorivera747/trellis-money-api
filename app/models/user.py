from sqlalchemy import Boolean, String, text
from sqlalchemy.dialects.postgresql import TIMESTAMP
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class User(Base):
    """Mirrors the Drizzle 'User' table in user.ts"""

    __tablename__ = "User"

    user_id: Mapped[str] = mapped_column("user_id", String, primary_key=True)
    customer_id: Mapped[str | None] = mapped_column("customer_id", String, unique=True, nullable=True)
    email: Mapped[str] = mapped_column("email", String, unique=True, nullable=False)
    full_name: Mapped[str | None] = mapped_column("full_name", String, nullable=True)
    email_verified: Mapped[bool] = mapped_column("email_verified", Boolean, server_default=text("false"))
    phone_verified: Mapped[bool] = mapped_column("phone_verified", Boolean, server_default=text("false"))
    phone: Mapped[str | None] = mapped_column("phone", String, nullable=True)
    created_at: Mapped[str] = mapped_column(
        "created_at", TIMESTAMP(timezone=True), server_default=text("CURRENT_TIMESTAMP"), nullable=False
    )
    updated_at: Mapped[str] = mapped_column(
        "updated_at", TIMESTAMP(timezone=True), server_default=text("CURRENT_TIMESTAMP"), nullable=False
    )
