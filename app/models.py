from sqlmodel import SQLModel, Field, Relationship, Column, Text
from datetime import datetime
from typing import Optional, List
from enum import Enum


class RiskLevel(str, Enum):
    LOW = "Low"
    MEDIUM = "Medium"
    HIGH = "High"


class CostLevel(str, Enum):
    LOW = "$"
    MEDIUM = "$$"
    HIGH = "$$$"
    VERY_HIGH = "$$$$"


class ForecastType(str, Enum):
    LINEAR_GROWTH = "Linear Growth"
    HIGH_GROWTH_POTENTIAL = "High-Growth Potential"
    MODERATE_GROWTH = "Moderate Growth"
    DECLINE = "Decline"
    STABLE = "Stable"


# Persistent models (stored in database)
class Decision(SQLModel, table=True):
    __tablename__ = "decisions"  # type: ignore[assignment]

    id: Optional[int] = Field(default=None, primary_key=True)
    title: str = Field(max_length=255, description="Concise, one-line summary")
    context: str = Field(sa_column=Column(Text), description="Context & Business Problem paragraph")
    key_metrics: str = Field(sa_column=Column(Text), description="Key Metrics & Data as formatted text")
    ai_ceo_recommendation: Optional[str] = Field(
        default=None, sa_column=Column(Text), description="AI CEO's preliminary recommendation"
    )
    confidence_level: Optional[int] = Field(
        default=None, ge=0, le=100, description="AI CEO's confidence level as percentage"
    )
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    # Relationships
    options: List["DecisionOption"] = Relationship(back_populates="decision")
    user_choices: List["UserChoice"] = Relationship(back_populates="decision")


class DecisionOption(SQLModel, table=True):
    __tablename__ = "decision_options"  # type: ignore[assignment]

    id: Optional[int] = Field(default=None, primary_key=True)
    decision_id: int = Field(foreign_key="decisions.id")
    option_text: str = Field(sa_column=Column(Text), description="Description of the option")
    cost: CostLevel = Field(description="Cost level using $ symbols")
    risk: RiskLevel = Field(description="Risk level assessment")
    forecast: ForecastType = Field(description="Expected outcome forecast")
    order_index: int = Field(default=0, description="Order of option presentation")
    created_at: datetime = Field(default_factory=datetime.utcnow)

    # Relationships
    decision: Decision = Relationship(back_populates="options")
    user_choices: List["UserChoice"] = Relationship(back_populates="chosen_option")


class UserChoice(SQLModel, table=True):
    __tablename__ = "user_choices"  # type: ignore[assignment]

    id: Optional[int] = Field(default=None, primary_key=True)
    decision_id: int = Field(foreign_key="decisions.id")
    chosen_option_id: int = Field(foreign_key="decision_options.id")
    user_id: str = Field(max_length=100, description="User identifier (e.g., 'admin')")
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    notes: Optional[str] = Field(default=None, max_length=1000, description="Optional user notes on the decision")

    # Relationships
    decision: Decision = Relationship(back_populates="user_choices")
    chosen_option: DecisionOption = Relationship(back_populates="user_choices")


# Non-persistent schemas (for validation, forms, API requests/responses)
class DecisionCreate(SQLModel, table=False):
    title: str = Field(max_length=255)
    context: str
    key_metrics: str
    ai_ceo_recommendation: Optional[str] = Field(default=None)
    confidence_level: Optional[int] = Field(default=None, ge=0, le=100)


class DecisionOptionCreate(SQLModel, table=False):
    option_text: str
    cost: CostLevel
    risk: RiskLevel
    forecast: ForecastType
    order_index: int = Field(default=0)


class UserChoiceCreate(SQLModel, table=False):
    decision_id: int
    chosen_option_id: int
    user_id: str = Field(max_length=100)
    notes: Optional[str] = Field(default=None, max_length=1000)


class DecisionResponse(SQLModel, table=False):
    id: int
    title: str
    context: str
    key_metrics: str
    ai_ceo_recommendation: Optional[str]
    confidence_level: Optional[int]
    created_at: str  # ISO format string
    options: List["DecisionOptionResponse"]


class DecisionOptionResponse(SQLModel, table=False):
    id: int
    option_text: str
    cost: CostLevel
    risk: RiskLevel
    forecast: ForecastType
    order_index: int


class UserChoiceResponse(SQLModel, table=False):
    id: int
    decision_id: int
    chosen_option_id: int
    user_id: str
    timestamp: str  # ISO format string
    notes: Optional[str]
    decision_title: str
    chosen_option_text: str
