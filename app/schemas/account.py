from decimal import Decimal

from pydantic import BaseModel, ConfigDict, field_serializer


class AccountResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    account_id: str
    available_balance: Decimal | None = None
    current_balance: Decimal | None = None
    limit_amount: Decimal | None = None
    mask: str | None = None
    account_name: str
    official_name: str | None = None
    type: str
    subtype: str | None = None
    expected_annual_return_rate: Decimal | None = None
    holder_category: str | None = None
    persistent_account_id: str | None = None
    verification_status: str | None = None
    verification_name: str | None = None
    item_id: str
    household_member_id: str
    created_at: str
    updated_at: str

    # Serialize Decimal as string to match the existing TypeScript/Drizzle numeric behavior
    @field_serializer("available_balance", "current_balance", "limit_amount", "expected_annual_return_rate")
    def serialize_decimal(self, value: Decimal | None) -> str | None:
        return str(value) if value is not None else None
