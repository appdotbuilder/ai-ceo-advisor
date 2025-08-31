import pytest

from app.database import reset_db
from app.mock_data import populate_mock_decisions
from app.decision_service import get_all_decisions, get_decision_by_id
from app.models import CostLevel, RiskLevel, ForecastType


@pytest.fixture()
def fresh_db():
    reset_db()
    yield
    reset_db()


def test_populate_mock_decisions(fresh_db):
    """Test that mock decisions are created correctly."""
    created_decisions = populate_mock_decisions()

    # Should create 9 decisions as defined in mock_data.py
    assert len(created_decisions) == 9

    # Verify all decisions have IDs
    for decision in created_decisions:
        assert decision.id is not None
        assert decision.title is not None
        assert len(decision.options) >= 3  # Each decision should have multiple options

    # Verify decisions are stored in database
    stored_decisions = get_all_decisions()
    assert len(stored_decisions) == 9


def test_content_strategy_decision_details(fresh_db):
    """Test specific details of the content strategy decision."""
    created_decisions = populate_mock_decisions()

    # Find the content strategy decision
    content_decision = None
    for decision in created_decisions:
        if "Content Strategy" in decision.title:
            content_decision = decision
            break

    assert content_decision is not None
    assert "Blog vs. Video" in content_decision.title
    assert "blog has been the primary driver" in content_decision.context
    assert "150k visits" in content_decision.key_metrics
    assert content_decision.confidence_level == 80
    assert "Hybrid approach" in content_decision.ai_ceo_recommendation

    # Verify it has 4 options as specified
    assert len(content_decision.options) == 4

    # Check specific options exist
    option_texts = [opt.option_text for opt in content_decision.options]
    assert any("Double down on the blog" in text for text in option_texts)
    assert any("Pivot to video" in text for text in option_texts)
    assert any("Hybrid approach" in text for text in option_texts)
    assert any("Defer decision" in text for text in option_texts)


def test_remote_work_decision_details(fresh_db):
    """Test specific details of the remote work decision."""
    created_decisions = populate_mock_decisions()

    # Find the remote work decision
    remote_decision = None
    for decision in created_decisions:
        if "Remote Work" in decision.title:
            remote_decision = decision
            break

    assert remote_decision is not None
    assert "Post-Pandemic" in remote_decision.title
    assert "pandemic restrictions have lifted" in remote_decision.context
    assert "78% prefer remote/hybrid" in remote_decision.context
    assert remote_decision.confidence_level == 75

    # Verify options include full remote, hybrid, etc.
    option_texts = [opt.option_text for opt in remote_decision.options]
    assert any("full in-office" in text.lower() for text in option_texts)
    assert any("fully remote" in text.lower() for text in option_texts)
    assert any("hybrid" in text.lower() for text in option_texts)


def test_ai_integration_decision_details(fresh_db):
    """Test specific details of the AI integration decision."""
    created_decisions = populate_mock_decisions()

    # Find the AI integration decision
    ai_decision = None
    for decision in created_decisions:
        if "AI Integration" in decision.title:
            ai_decision = decision
            break

    assert ai_decision is not None
    assert "Build vs. Buy vs. Partner" in ai_decision.title
    assert "AI capabilities into our core product" in ai_decision.context
    assert "$2.1M development cost" in ai_decision.key_metrics
    assert ai_decision.confidence_level == 85
    assert "Strategic partnership" in ai_decision.ai_ceo_recommendation


def test_acquisition_decision_details(fresh_db):
    """Test specific details of the acquisition decision."""
    created_decisions = populate_mock_decisions()

    # Find the acquisition decision
    acquisition_decision = None
    for decision in created_decisions:
        if "Acquisition" in decision.title:
            acquisition_decision = decision
            break

    assert acquisition_decision is not None
    assert "CompetitorTech" in acquisition_decision.title
    assert "founder retirement" in acquisition_decision.context
    assert "$8.5M" in acquisition_decision.key_metrics
    assert acquisition_decision.confidence_level == 76


def test_all_decisions_have_required_fields(fresh_db):
    """Test that all mock decisions have required fields populated."""
    created_decisions = populate_mock_decisions()

    for decision in created_decisions:
        # Required fields
        assert decision.title is not None and len(decision.title) > 0
        assert decision.context is not None and len(decision.context) > 0
        assert decision.key_metrics is not None and len(decision.key_metrics) > 0

        # Each decision should have AI recommendation and confidence
        assert decision.ai_ceo_recommendation is not None
        assert decision.confidence_level is not None
        assert 0 <= decision.confidence_level <= 100

        # Each decision should have at least 3 options
        assert len(decision.options) >= 3

        # All options should have valid enum values
        for option in decision.options:
            assert option.cost in [level.value for level in CostLevel]
            assert option.risk in [level.value for level in RiskLevel]
            assert option.forecast in [forecast.value for forecast in ForecastType]
            assert option.option_text is not None and len(option.option_text) > 0


def test_decision_uniqueness(fresh_db):
    """Test that all created decisions have unique titles."""
    created_decisions = populate_mock_decisions()

    titles = [decision.title for decision in created_decisions]
    assert len(titles) == len(set(titles))  # All titles should be unique


def test_mock_data_persistence(fresh_db):
    """Test that mock data persists and can be retrieved."""
    # Create mock data
    created_decisions = populate_mock_decisions()
    first_decision_id = created_decisions[0].id

    # Retrieve from database using service
    retrieved_decision = get_decision_by_id(first_decision_id)

    assert retrieved_decision is not None
    assert retrieved_decision.id == first_decision_id
    assert retrieved_decision.title == created_decisions[0].title
    assert len(retrieved_decision.options) == len(created_decisions[0].options)
