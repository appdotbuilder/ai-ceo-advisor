import pytest

from app.database import reset_db
from app.decision_service import (
    create_decision_with_options,
    get_all_decisions,
    get_decision_by_id,
    record_user_choice,
    get_user_choices,
    get_choice_statistics,
)
from app.models import DecisionCreate, DecisionOptionCreate, UserChoiceCreate, CostLevel, RiskLevel, ForecastType


@pytest.fixture()
def fresh_db():
    reset_db()
    yield
    reset_db()


@pytest.fixture()
def sample_decision_data():
    decision = DecisionCreate(
        title="Test Decision: Strategic Choice",
        context="This is a test decision context explaining the business problem.",
        key_metrics="Test metrics:\n• Metric 1: 100\n• Metric 2: 200",
        ai_ceo_recommendation="Test recommendation",
        confidence_level=85,
    )

    options = [
        DecisionOptionCreate(
            option_text="Option A: Conservative approach",
            cost=CostLevel.LOW,
            risk=RiskLevel.LOW,
            forecast=ForecastType.STABLE,
            order_index=1,
        ),
        DecisionOptionCreate(
            option_text="Option B: Aggressive approach",
            cost=CostLevel.HIGH,
            risk=RiskLevel.HIGH,
            forecast=ForecastType.HIGH_GROWTH_POTENTIAL,
            order_index=2,
        ),
    ]

    return decision, options


def test_create_decision_with_options(fresh_db, sample_decision_data):
    """Test creating a decision scenario with options."""
    decision_data, options_data = sample_decision_data

    result = create_decision_with_options(decision_data, options_data)

    assert result.id is not None
    assert result.title == "Test Decision: Strategic Choice"
    assert result.context == "This is a test decision context explaining the business problem."
    assert result.key_metrics == "Test metrics:\n• Metric 1: 100\n• Metric 2: 200"
    assert result.ai_ceo_recommendation == "Test recommendation"
    assert result.confidence_level == 85
    assert len(result.options) == 2

    # Check options are ordered correctly
    assert result.options[0].option_text == "Option A: Conservative approach"
    assert result.options[0].cost == CostLevel.LOW
    assert result.options[0].risk == RiskLevel.LOW
    assert result.options[0].forecast == ForecastType.STABLE

    assert result.options[1].option_text == "Option B: Aggressive approach"
    assert result.options[1].cost == CostLevel.HIGH
    assert result.options[1].risk == RiskLevel.HIGH
    assert result.options[1].forecast == ForecastType.HIGH_GROWTH_POTENTIAL


def test_create_decision_without_ai_recommendation(fresh_db):
    """Test creating decision without AI recommendation."""
    decision_data = DecisionCreate(title="Simple Decision", context="Simple context", key_metrics="Simple metrics")

    options_data = [
        DecisionOptionCreate(
            option_text="Only option",
            cost=CostLevel.MEDIUM,
            risk=RiskLevel.MEDIUM,
            forecast=ForecastType.MODERATE_GROWTH,
            order_index=1,
        )
    ]

    result = create_decision_with_options(decision_data, options_data)

    assert result.ai_ceo_recommendation is None
    assert result.confidence_level is None


def test_get_all_decisions_empty(fresh_db):
    """Test getting all decisions when database is empty."""
    decisions = get_all_decisions()
    assert decisions == []


def test_get_all_decisions_with_data(fresh_db, sample_decision_data):
    """Test getting all decisions with data."""
    decision_data, options_data = sample_decision_data

    # Create two decisions
    create_decision_with_options(decision_data, options_data)

    decision_data2 = DecisionCreate(title="Second Decision", context="Second context", key_metrics="Second metrics")
    create_decision_with_options(decision_data2, options_data)

    decisions = get_all_decisions()
    assert len(decisions) == 2
    assert decisions[0].title == "Test Decision: Strategic Choice"
    assert decisions[1].title == "Second Decision"


def test_get_decision_by_id_exists(fresh_db, sample_decision_data):
    """Test getting decision by ID when it exists."""
    decision_data, options_data = sample_decision_data
    created = create_decision_with_options(decision_data, options_data)

    result = get_decision_by_id(created.id)

    assert result is not None
    assert result.id == created.id
    assert result.title == created.title
    assert len(result.options) == 2


def test_get_decision_by_id_not_exists(fresh_db):
    """Test getting decision by ID when it doesn't exist."""
    result = get_decision_by_id(999)
    assert result is None


def test_record_user_choice_valid(fresh_db, sample_decision_data):
    """Test recording a valid user choice."""
    decision_data, options_data = sample_decision_data
    created = create_decision_with_options(decision_data, options_data)

    choice_data = UserChoiceCreate(
        decision_id=created.id,
        chosen_option_id=created.options[0].id,
        user_id="test_user",
        notes="This seems like the safest option",
    )

    result = record_user_choice(choice_data)

    assert result.id is not None
    assert result.decision_id == created.id
    assert result.chosen_option_id == created.options[0].id
    assert result.user_id == "test_user"
    assert result.notes == "This seems like the safest option"
    assert result.decision_title == created.title
    assert result.chosen_option_text == created.options[0].option_text


def test_record_user_choice_without_notes(fresh_db, sample_decision_data):
    """Test recording user choice without notes."""
    decision_data, options_data = sample_decision_data
    created = create_decision_with_options(decision_data, options_data)

    choice_data = UserChoiceCreate(decision_id=created.id, chosen_option_id=created.options[1].id, user_id="admin")

    result = record_user_choice(choice_data)

    assert result.notes is None
    assert result.user_id == "admin"


def test_record_user_choice_invalid_decision(fresh_db):
    """Test recording choice for non-existent decision."""
    choice_data = UserChoiceCreate(decision_id=999, chosen_option_id=1, user_id="test_user")

    with pytest.raises(ValueError, match="Decision with ID 999 not found"):
        record_user_choice(choice_data)


def test_record_user_choice_invalid_option(fresh_db, sample_decision_data):
    """Test recording choice for non-existent option."""
    decision_data, options_data = sample_decision_data
    created = create_decision_with_options(decision_data, options_data)

    choice_data = UserChoiceCreate(decision_id=created.id, chosen_option_id=999, user_id="test_user")

    with pytest.raises(ValueError, match="Decision option with ID 999 not found"):
        record_user_choice(choice_data)


def test_record_user_choice_option_wrong_decision(fresh_db, sample_decision_data):
    """Test recording choice where option doesn't belong to decision."""
    decision_data, options_data = sample_decision_data
    created1 = create_decision_with_options(decision_data, options_data)

    # Create second decision
    decision_data2 = DecisionCreate(title="Second Decision", context="Second context", key_metrics="Second metrics")
    created2 = create_decision_with_options(decision_data2, options_data)

    # Try to use option from decision2 with decision1
    choice_data = UserChoiceCreate(
        decision_id=created1.id, chosen_option_id=created2.options[0].id, user_id="test_user"
    )

    with pytest.raises(ValueError, match="Option does not belong to the specified decision"):
        record_user_choice(choice_data)


def test_get_user_choices_empty(fresh_db):
    """Test getting user choices when none exist."""
    choices = get_user_choices("test_user")
    assert choices == []


def test_get_user_choices_with_data(fresh_db, sample_decision_data):
    """Test getting user choices with data."""
    decision_data, options_data = sample_decision_data
    created = create_decision_with_options(decision_data, options_data)

    # Record two choices for same user
    choice1 = UserChoiceCreate(
        decision_id=created.id, chosen_option_id=created.options[0].id, user_id="test_user", notes="First choice"
    )
    choice2 = UserChoiceCreate(
        decision_id=created.id, chosen_option_id=created.options[1].id, user_id="test_user", notes="Second choice"
    )

    record_user_choice(choice1)
    record_user_choice(choice2)

    # Record choice for different user
    choice3 = UserChoiceCreate(decision_id=created.id, chosen_option_id=created.options[0].id, user_id="other_user")
    record_user_choice(choice3)

    # Get choices for test_user only
    choices = get_user_choices("test_user")
    assert len(choices) == 2

    # Should be ordered by timestamp desc (most recent first)
    assert choices[0].notes == "Second choice"
    assert choices[1].notes == "First choice"

    # Verify other user's choice not included
    other_choices = get_user_choices("other_user")
    assert len(other_choices) == 1


def test_get_choice_statistics_no_votes(fresh_db, sample_decision_data):
    """Test getting choice statistics when no votes exist."""
    decision_data, options_data = sample_decision_data
    created = create_decision_with_options(decision_data, options_data)

    stats = get_choice_statistics(created.id)

    assert stats["decision_id"] == created.id
    assert stats["total_votes"] == 0
    assert len(stats["option_statistics"]) == 2

    # All options should have 0 votes
    for option_id, data in stats["option_statistics"].items():
        assert data["votes"] == 0
        assert "option_text" in data
        assert "cost" in data
        assert "risk" in data
        assert "forecast" in data


def test_get_choice_statistics_with_votes(fresh_db, sample_decision_data):
    """Test getting choice statistics with actual votes."""
    decision_data, options_data = sample_decision_data
    created = create_decision_with_options(decision_data, options_data)

    # Record multiple choices
    choices = [
        UserChoiceCreate(decision_id=created.id, chosen_option_id=created.options[0].id, user_id="user1"),
        UserChoiceCreate(decision_id=created.id, chosen_option_id=created.options[0].id, user_id="user2"),
        UserChoiceCreate(decision_id=created.id, chosen_option_id=created.options[1].id, user_id="user3"),
    ]

    for choice in choices:
        record_user_choice(choice)

    stats = get_choice_statistics(created.id)

    assert stats["decision_id"] == created.id
    assert stats["total_votes"] == 3

    # Check vote distribution
    option_stats = stats["option_statistics"]
    option1_votes = option_stats[created.options[0].id]["votes"]
    option2_votes = option_stats[created.options[1].id]["votes"]

    assert option1_votes == 2
    assert option2_votes == 1


def test_get_choice_statistics_nonexistent_decision(fresh_db):
    """Test getting statistics for non-existent decision."""
    stats = get_choice_statistics(999)

    assert stats["decision_id"] == 999
    assert stats["total_votes"] == 0
    assert stats["option_statistics"] == {}


def test_confidence_level_boundaries(fresh_db):
    """Test confidence level validation boundaries."""
    decision_data = DecisionCreate(
        title="Boundary Test",
        context="Testing boundaries",
        key_metrics="Boundary metrics",
        confidence_level=100,  # Maximum allowed
    )

    options_data = [
        DecisionOptionCreate(
            option_text="Test option",
            cost=CostLevel.LOW,
            risk=RiskLevel.LOW,
            forecast=ForecastType.STABLE,
            order_index=1,
        )
    ]

    result = create_decision_with_options(decision_data, options_data)
    assert result.confidence_level == 100

    # Test minimum boundary
    decision_data.confidence_level = 0
    result2 = create_decision_with_options(decision_data, options_data)
    assert result2.confidence_level == 0


def test_option_ordering(fresh_db):
    """Test that options are returned in correct order."""
    decision_data = DecisionCreate(
        title="Ordering Test", context="Testing option ordering", key_metrics="Order metrics"
    )

    # Create options with non-sequential order indices
    options_data = [
        DecisionOptionCreate(
            option_text="Third option",
            cost=CostLevel.LOW,
            risk=RiskLevel.LOW,
            forecast=ForecastType.STABLE,
            order_index=3,
        ),
        DecisionOptionCreate(
            option_text="First option",
            cost=CostLevel.LOW,
            risk=RiskLevel.LOW,
            forecast=ForecastType.STABLE,
            order_index=1,
        ),
        DecisionOptionCreate(
            option_text="Second option",
            cost=CostLevel.LOW,
            risk=RiskLevel.LOW,
            forecast=ForecastType.STABLE,
            order_index=2,
        ),
    ]

    result = create_decision_with_options(decision_data, options_data)

    # Verify options are returned in order_index order
    assert result.options[0].option_text == "First option"
    assert result.options[1].option_text == "Second option"
    assert result.options[2].option_text == "Third option"


def test_user_choices_timestamp_ordering(fresh_db, sample_decision_data):
    """Test that user choices are returned in timestamp descending order."""
    decision_data, options_data = sample_decision_data
    created = create_decision_with_options(decision_data, options_data)

    # Record choices with small delays to ensure different timestamps
    import time

    record_user_choice(
        UserChoiceCreate(
            decision_id=created.id, chosen_option_id=created.options[0].id, user_id="test_user", notes="First choice"
        )
    )

    time.sleep(0.01)  # Small delay

    record_user_choice(
        UserChoiceCreate(
            decision_id=created.id, chosen_option_id=created.options[1].id, user_id="test_user", notes="Second choice"
        )
    )

    choices = get_user_choices("test_user")

    assert len(choices) == 2
    # Most recent should be first
    assert choices[0].notes == "Second choice"
    assert choices[1].notes == "First choice"


def test_multiple_users_same_decision(fresh_db, sample_decision_data):
    """Test multiple users making choices on the same decision."""
    decision_data, options_data = sample_decision_data
    created = create_decision_with_options(decision_data, options_data)

    # Multiple users make different choices
    users_choices = [
        ("admin", created.options[0].id, "Admin choice"),
        ("manager", created.options[1].id, "Manager choice"),
        ("board_member", created.options[0].id, "Board choice"),
    ]

    for user_id, option_id, notes in users_choices:
        record_user_choice(
            UserChoiceCreate(decision_id=created.id, chosen_option_id=option_id, user_id=user_id, notes=notes)
        )

    # Verify each user sees only their choices
    admin_choices = get_user_choices("admin")
    assert len(admin_choices) == 1
    assert admin_choices[0].notes == "Admin choice"

    manager_choices = get_user_choices("manager")
    assert len(manager_choices) == 1
    assert manager_choices[0].notes == "Manager choice"

    # Verify statistics include all votes
    stats = get_choice_statistics(created.id)
    assert stats["total_votes"] == 3
