from sqlmodel import SQLModel, Field, Relationship, Column, JSON
from datetime import datetime
from typing import Optional, List, Dict, Any
from enum import Enum


class BusinessDomain(str, Enum):
    """Business domains for decision categorization"""

    MARKETING = "marketing"
    PRODUCT_DEVELOPMENT = "product_development"
    FINANCIAL = "financial"
    OPERATIONAL = "operational"


class DecisionStatus(str, Enum):
    """Status of a decision"""

    PENDING = "pending"
    ANSWERED = "answered"
    SKIPPED = "skipped"


# Persistent models (stored in database)
class User(SQLModel, table=True):
    """Single business owner user"""

    __tablename__ = "users"  # type: ignore[assignment]

    id: Optional[int] = Field(default=None, primary_key=True)
    name: str = Field(max_length=100)
    email: str = Field(unique=True, max_length=255)
    company_name: str = Field(max_length=200)
    industry: Optional[str] = Field(default=None, max_length=100)
    company_stage: Optional[str] = Field(default=None, max_length=50)  # e.g., "startup", "growth", "established"
    is_active: bool = Field(default=True)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    last_active: Optional[datetime] = Field(default=None)

    # Relationships
    user_responses: List["UserResponse"] = Relationship(back_populates="user")


class DecisionCategory(SQLModel, table=True):
    """Categories for organizing decisions by business domain"""

    __tablename__ = "decision_categories"  # type: ignore[assignment]

    id: Optional[int] = Field(default=None, primary_key=True)
    name: str = Field(max_length=100, unique=True)
    domain: BusinessDomain = Field(description="Business domain this category belongs to")
    description: str = Field(max_length=500)
    is_active: bool = Field(default=True)
    created_at: datetime = Field(default_factory=datetime.utcnow)

    # Relationships
    decisions: List["Decision"] = Relationship(back_populates="category")


class Decision(SQLModel, table=True):
    """Individual business decisions to be made"""

    __tablename__ = "decisions"  # type: ignore[assignment]

    id: Optional[int] = Field(default=None, primary_key=True)
    title: str = Field(max_length=200)
    description: str = Field(max_length=1000)
    question: str = Field(max_length=500, description="The actual question presented to the user")
    category_id: int = Field(foreign_key="decision_categories.id")
    priority: int = Field(default=1, ge=1, le=5, description="Priority level 1-5, 5 being highest")
    context_info: Optional[Dict[str, Any]] = Field(
        default=None, sa_column=Column(JSON), description="Additional context or parameters"
    )
    is_active: bool = Field(default=True)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    # Relationships
    category: DecisionCategory = Relationship(back_populates="decisions")
    choices: List["DecisionChoice"] = Relationship(back_populates="decision")
    user_responses: List["UserResponse"] = Relationship(back_populates="decision")


class DecisionChoice(SQLModel, table=True):
    """Available choices for each decision"""

    __tablename__ = "decision_choices"  # type: ignore[assignment]

    id: Optional[int] = Field(default=None, primary_key=True)
    decision_id: int = Field(foreign_key="decisions.id")
    choice_key: str = Field(max_length=10, description="Short identifier like 'A', 'B', 'yes', 'no', '1', '2'")
    choice_text: str = Field(max_length=300, description="Full text of the choice")
    description: Optional[str] = Field(default=None, max_length=500, description="Additional explanation of the choice")
    order_index: int = Field(default=0, description="Order in which choice should be displayed")
    is_active: bool = Field(default=True)

    # Relationships
    decision: Decision = Relationship(back_populates="choices")
    user_responses: List["UserResponse"] = Relationship(back_populates="selected_choice")


class UserResponse(SQLModel, table=True):
    """User's responses to decisions"""

    __tablename__ = "user_responses"  # type: ignore[assignment]

    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: int = Field(foreign_key="users.id")
    decision_id: int = Field(foreign_key="decisions.id")
    selected_choice_id: Optional[int] = Field(default=None, foreign_key="decision_choices.id")
    status: DecisionStatus = Field(default=DecisionStatus.PENDING)
    notes: Optional[str] = Field(default=None, max_length=1000, description="Optional user notes about their decision")
    confidence_level: Optional[int] = Field(
        default=None, ge=1, le=5, description="User's confidence in their choice (1-5)"
    )
    response_time_seconds: Optional[int] = Field(default=None, description="Time taken to make the decision")
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    # Relationships
    user: User = Relationship(back_populates="user_responses")
    decision: Decision = Relationship(back_populates="user_responses")
    selected_choice: Optional[DecisionChoice] = Relationship(back_populates="user_responses")


class DecisionSession(SQLModel, table=True):
    """Sessions for grouping related decisions or tracking user sessions"""

    __tablename__ = "decision_sessions"  # type: ignore[assignment]

    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: int = Field(foreign_key="users.id")
    session_name: str = Field(max_length=200)
    domain_focus: Optional[BusinessDomain] = Field(default=None, description="Primary business domain for this session")
    started_at: datetime = Field(default_factory=datetime.utcnow)
    completed_at: Optional[datetime] = Field(default=None)
    total_decisions: int = Field(default=0)
    decisions_answered: int = Field(default=0)
    session_notes: Optional[str] = Field(default=None, max_length=1000)
    session_metadata: Optional[Dict[str, Any]] = Field(default=None, sa_column=Column(JSON))

    # Relationships - using string reference to avoid circular imports
    user: User = Relationship()


# Non-persistent schemas (for validation, forms, API requests/responses)
class UserCreate(SQLModel, table=False):
    name: str = Field(max_length=100)
    email: str = Field(max_length=255)
    company_name: str = Field(max_length=200)
    industry: Optional[str] = Field(default=None, max_length=100)
    company_stage: Optional[str] = Field(default=None, max_length=50)


class UserUpdate(SQLModel, table=False):
    name: Optional[str] = Field(default=None, max_length=100)
    email: Optional[str] = Field(default=None, max_length=255)
    company_name: Optional[str] = Field(default=None, max_length=200)
    industry: Optional[str] = Field(default=None, max_length=100)
    company_stage: Optional[str] = Field(default=None, max_length=50)
    is_active: Optional[bool] = Field(default=None)


class DecisionCategoryCreate(SQLModel, table=False):
    name: str = Field(max_length=100)
    domain: BusinessDomain
    description: str = Field(max_length=500)


class DecisionCreate(SQLModel, table=False):
    title: str = Field(max_length=200)
    description: str = Field(max_length=1000)
    question: str = Field(max_length=500)
    category_id: int
    priority: int = Field(default=1, ge=1, le=5)
    context_info: Optional[Dict[str, Any]] = Field(default=None)


class DecisionChoiceCreate(SQLModel, table=False):
    decision_id: int
    choice_key: str = Field(max_length=10)
    choice_text: str = Field(max_length=300)
    description: Optional[str] = Field(default=None, max_length=500)
    order_index: int = Field(default=0)


class UserResponseCreate(SQLModel, table=False):
    user_id: int
    decision_id: int
    selected_choice_id: Optional[int] = Field(default=None)
    status: DecisionStatus = Field(default=DecisionStatus.PENDING)
    notes: Optional[str] = Field(default=None, max_length=1000)
    confidence_level: Optional[int] = Field(default=None, ge=1, le=5)
    response_time_seconds: Optional[int] = Field(default=None)


class UserResponseUpdate(SQLModel, table=False):
    selected_choice_id: Optional[int] = Field(default=None)
    status: Optional[DecisionStatus] = Field(default=None)
    notes: Optional[str] = Field(default=None, max_length=1000)
    confidence_level: Optional[int] = Field(default=None, ge=1, le=5)
    response_time_seconds: Optional[int] = Field(default=None)


class DecisionSessionCreate(SQLModel, table=False):
    user_id: int
    session_name: str = Field(max_length=200)
    domain_focus: Optional[BusinessDomain] = Field(default=None)
    session_notes: Optional[str] = Field(default=None, max_length=1000)
    session_metadata: Optional[Dict[str, Any]] = Field(default=None)


class DecisionSessionUpdate(SQLModel, table=False):
    session_name: Optional[str] = Field(default=None, max_length=200)
    completed_at: Optional[datetime] = Field(default=None)
    total_decisions: Optional[int] = Field(default=None)
    decisions_answered: Optional[int] = Field(default=None)
    session_notes: Optional[str] = Field(default=None, max_length=1000)
    session_metadata: Optional[Dict[str, Any]] = Field(default=None)
