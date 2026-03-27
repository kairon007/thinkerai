from datetime import datetime
from typing import Optional, Tuple
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.models.user import User
from app.database import settings


FREE_QUERIES_PER_MONTH = 3


async def check_rate_limit(user: User) -> Tuple[bool, Optional[datetime]]:
    """
    Check if user has available queries based on their tier.

    Returns:
        Tuple of (allowed: bool, reset_date: Optional[datetime])
        - If allowed=False, reset_date indicates when the quota resets
        - If allowed=True, reset_date is None
    """
    now = datetime.utcnow()

    # Check if we need to reset the billing cycle
    user_month = user.billing_cycle_reset.month
    user_year = user.billing_cycle_reset.year
    current_month = now.month
    current_year = now.year

    # Reset if it's a new month
    if user_month != current_month or user_year != current_year:
        user.queries_used_this_month = 0
        # Set reset to first day of current month
        if current_month == 12:
            user.billing_cycle_reset = datetime(current_year + 1, 1, 1)
        else:
            user.billing_cycle_reset = datetime(current_year, current_month, 1)

    # Free tier: check if they've used their quota
    if user.subscription_tier == "free":
        if user.queries_used_this_month >= FREE_QUERIES_PER_MONTH:
            # Calculate next reset date (first of next month)
            if current_month == 12:
                next_reset = datetime(current_year + 1, 1, 1)
            else:
                next_reset = datetime(current_year, current_month + 1, 1)
            return False, next_reset
        return True, None

    # Paid tier: always allowed
    return True, None


async def increment_usage(db: AsyncSession, user: User) -> None:
    """
    Increment the user's query count for this billing cycle.
    Call this after a successful analysis.
    """
    user.queries_used_this_month += 1
    await db.commit()


async def check_and_consume_quota(db: AsyncSession, user: User) -> Tuple[bool, Optional[datetime]]:
    """
    Check rate limit AND increment usage in one operation.
    Use this for the analysis endpoint.
    """
    # Check first
    allowed, reset_date = await check_rate_limit(user)
    if not allowed:
        return False, reset_date

    # Then increment
    user.queries_used_this_month += 1
    await db.commit()

    return True, None


async def get_quota_info(user: User) -> dict:
    """
    Get quota information for a user.
    Returns dict with queries_remaining, reset_date, etc.
    """
    now = datetime.utcnow()
    current_month = now.month
    current_year = now.year
    user_month = user.billing_cycle_reset.month
    user_year = user.billing_cycle_reset.year

    # Check if cycle should be reset
    if user_month != current_month or user_year != current_year:
        remaining = FREE_QUERIES_PER_MONTH
        reset_date = datetime(current_year, current_month, 1)
    else:
        if user.subscription_tier == "free":
            remaining = max(0, FREE_QUERIES_PER_MONTH - user.queries_used_this_month)
            reset_date = user.billing_cycle_reset
        else:
            remaining = -1  # Unlimited
            reset_date = None

    return {
        "queries_used": user.queries_used_this_month,
        "queries_remaining": remaining,
        "reset_date": reset_date,
        "tier": user.subscription_tier,
    }
