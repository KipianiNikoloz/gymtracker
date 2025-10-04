"""Domain enums for GymTracker models."""
from __future__ import annotations

from enum import Enum


class GymType(str, Enum):
    COMMERCIAL = "commercial"
    CROSSFIT = "crossfit"
    BOUTIQUE = "boutique"
    MMA = "mma"
    YOGA = "yoga"
    OTHER = "other"


class ClassType(str, Enum):
    YOGA = "yoga"
    PILATES = "pilates"
    HIIT = "hiit"
    CROSSFIT = "crossfit"
    SPIN = "spin"
    BOXING = "boxing"
    STRENGTH = "strength"
    CARDIO = "cardio"
    OTHER = "other"


class SubscriptionStatus(str, Enum):
    ACTIVE = "active"
    INCOMPLETE = "incomplete"
    PAST_DUE = "past_due"
    CANCELED = "canceled"
    PAUSED = "paused"
    TRIALING = "trialing"


class BookingStatus(str, Enum):
    BOOKED = "booked"
    CANCELLED = "cancelled"
    ATTENDED = "attended"
    NO_SHOW = "no_show"


class PlanPeriodUnit(str, Enum):
    WEEK = "week"
    MONTH = "month"


class PaymentStatus(str, Enum):
    PENDING = "pending"
    SUCCEEDED = "succeeded"
    FAILED = "failed"
    REFUNDED = "refunded"
    PARTIALLY_REFUNDED = "partially_refunded"
