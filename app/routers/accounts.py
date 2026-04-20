from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import distinct, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.auth import get_current_user
from app.core.database import get_db
from app.models.account import Account
from app.models.household_member import HouseholdMember
from app.schemas.account import AccountResponse

router = APIRouter(prefix="/api/accounts", tags=["accounts"])


@router.get("", response_model=list[AccountResponse])
async def get_accounts(
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """
    Returns all financial accounts linked to the authenticated user's household(s).

    Mirrors GET /api/accounts in the Next.js app. The query chain is:
      user → HouseholdMember rows → Item IDs (via Account join) → Accounts

    Requires: Authorization: Bearer <supabase_access_token>
    """
    user_id = current_user["id"]

    # Step 1: find every household_member_id that belongs to any household the user is part of.
    # Mirrors getMembers(userId) in members.ts.
    user_household_ids_subq = (
        select(HouseholdMember.household_id)
        .where(HouseholdMember.user_id == user_id)
        .scalar_subquery()
    )
    members_result = await db.execute(
        select(HouseholdMember.household_member_id).where(
            HouseholdMember.household_id.in_(user_household_ids_subq)
        )
    )
    household_member_ids = [row[0] for row in members_result.all()]

    if not household_member_ids:
        raise HTTPException(status_code=404, detail="No household membership found")

    # Step 2: get distinct item_ids linked to those household members through the Account table.
    # Mirrors getItemsByHouseholdMemberIds() in getItem.ts.
    items_result = await db.execute(
        select(distinct(Account.item_id)).where(
            Account.household_member_id.in_(household_member_ids)
        )
    )
    item_ids = [row[0] for row in items_result.all()]

    if not item_ids:
        raise HTTPException(status_code=404, detail="No connected financial institutions found")

    # Step 3: fetch accounts for those items, ordered by current_balance descending.
    # Mirrors getAccountsFromItems() in getAccount.ts.
    accounts_result = await db.execute(
        select(Account)
        .where(Account.item_id.in_(item_ids))
        .order_by(Account.current_balance.desc())
    )
    accounts = accounts_result.scalars().all()

    return accounts
