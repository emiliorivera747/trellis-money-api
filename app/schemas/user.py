from pydantic import BaseModel, ConfigDict


class UserResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    user_id: str
    customer_id: str | None = None
    email: str
    full_name: str | None = None
    email_verified: bool = False
    phone_verified: bool = False
    phone: str | None = None
    created_at: str
    updated_at: str
