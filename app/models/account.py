from sqlalchemy import Numeric, String, text
from sqlalchemy.dialects.postgresql import TIMESTAMP
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class Account(Base):
    """Mirrors the Drizzle 'Account' table in account.ts"""

    __tablename__ = "Account"

    account_id: Mapped[str] = mapped_column("account_id", String, primary_key=True)
    available_balance: Mapped[str | None] = mapped_column(
        "available_balance", Numeric(28, 8), server_default=text("0"), nullable=True
    )
    current_balance: Mapped[str | None] = mapped_column(
        "current_balance", Numeric(28, 8), server_default=text("0"), nullable=True
    )
    limit_amount: Mapped[str | None] = mapped_column(
        "limit_amount", Numeric(28, 8), server_default=text("0"), nullable=True
    )
    mask: Mapped[str | None] = mapped_column("mask", String(4), nullable=True)
    account_name: Mapped[str] = mapped_column("account_name", String, nullable=False)
    official_name: Mapped[str | None] = mapped_column("official_name", String, nullable=True)
    # type is a PostgreSQL enum; read as String for simplicity
    type: Mapped[str] = mapped_column("type", String, nullable=False)
    subtype: Mapped[str | None] = mapped_column("subtype", String(50), nullable=True)
    expected_annual_return_rate: Mapped[str | None] = mapped_column(
        "expected_annual_return_rate", Numeric(6, 4), server_default=text("0.06"), nullable=True
    )
    holder_category: Mapped[str | None] = mapped_column("holder_category", String(20), nullable=True)
    persistent_account_id: Mapped[str | None] = mapped_column("persistent_account_id", String, nullable=True)
    # verification_status is a PostgreSQL enum; read as String for simplicity
    verification_status: Mapped[str | None] = mapped_column("verification_status", String, nullable=True)
    verification_name: Mapped[str | None] = mapped_column("verification_name", String, nullable=True)
    item_id: Mapped[str] = mapped_column("item_id", String, nullable=False)
    household_member_id: Mapped[str] = mapped_column("household_member_id", String, nullable=False)
    created_at: Mapped[str] = mapped_column(
        "created_at", TIMESTAMP(timezone=True), server_default=text("CURRENT_TIMESTAMP"), nullable=False
    )
    updated_at: Mapped[str] = mapped_column(
        "updated_at", TIMESTAMP(timezone=True), server_default=text("CURRENT_TIMESTAMP"), nullable=False
    )
