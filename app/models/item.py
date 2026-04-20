from sqlalchemy import String, text
from sqlalchemy.dialects.postgresql import TIMESTAMP
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class Item(Base):
    """Mirrors the Drizzle 'Item' table in item.ts"""

    __tablename__ = "Item"

    item_id: Mapped[str] = mapped_column("item_id", String, primary_key=True)
    user_id: Mapped[str] = mapped_column("user_id", String, nullable=False)
    institution_id: Mapped[str | None] = mapped_column("institution_id", String, nullable=True)
    institution_name: Mapped[str | None] = mapped_column("institution_name", String, nullable=True)
    # access_token is intentionally not exposed in API responses
    access_token: Mapped[str] = mapped_column("access_token", String, nullable=False)
    webhook: Mapped[str | None] = mapped_column("webhook", String, nullable=True)
    error_type: Mapped[str | None] = mapped_column("error_type", String, nullable=True)
    error_code: Mapped[str | None] = mapped_column("error_code", String, nullable=True)
    created_at: Mapped[str] = mapped_column(
        "created_at", TIMESTAMP(timezone=True), server_default=text("CURRENT_TIMESTAMP"), nullable=False
    )
    updated_at: Mapped[str | None] = mapped_column("updated_at", TIMESTAMP(timezone=True), nullable=True)
