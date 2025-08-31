from typing import List, Optional
from sqlmodel import select

from app.database import get_session
from app.models import (
    Decision,
    DecisionOption,
    UserChoice,
    DecisionCreate,
    DecisionOptionCreate,
    UserChoiceCreate,
    DecisionResponse,
    DecisionOptionResponse,
    UserChoiceResponse,
)


def create_decision_with_options(
    decision_data: DecisionCreate, options_data: List[DecisionOptionCreate]
) -> DecisionResponse:
    """Create a new decision scenario with its options."""
    with get_session() as session:
        # Create decision
        decision = Decision(**decision_data.model_dump())
        session.add(decision)
        session.commit()
        session.refresh(decision)

        if decision.id is None:
            raise ValueError("Failed to create decision")

        # Create options
        options = []
        for option_data in options_data:
            option = DecisionOption(decision_id=decision.id, **option_data.model_dump())
            session.add(option)
            options.append(option)

        session.commit()

        # Refresh all options to get IDs
        for option in options:
            session.refresh(option)

        # Convert to response format
        return DecisionResponse(
            id=decision.id,
            title=decision.title,
            context=decision.context,
            key_metrics=decision.key_metrics,
            ai_ceo_recommendation=decision.ai_ceo_recommendation,
            confidence_level=decision.confidence_level,
            created_at=decision.created_at.isoformat(),
            options=[
                DecisionOptionResponse(
                    id=option.id if option.id is not None else 0,
                    option_text=option.option_text,
                    cost=option.cost,
                    risk=option.risk,
                    forecast=option.forecast,
                    order_index=option.order_index,
                )
                for option in sorted(options, key=lambda x: x.order_index)
            ],
        )


def get_all_decisions() -> List[DecisionResponse]:
    """Get all decision scenarios with their options."""
    with get_session() as session:
        statement = select(Decision)
        decisions = session.exec(statement).all()

        result = []
        for decision in decisions:
            if decision.id is None:
                continue

            # Get options for this decision
            options_statement = select(DecisionOption).where(DecisionOption.decision_id == decision.id)
            options = session.exec(options_statement).all()

            result.append(
                DecisionResponse(
                    id=decision.id,
                    title=decision.title,
                    context=decision.context,
                    key_metrics=decision.key_metrics,
                    ai_ceo_recommendation=decision.ai_ceo_recommendation,
                    confidence_level=decision.confidence_level,
                    created_at=decision.created_at.isoformat(),
                    options=[
                        DecisionOptionResponse(
                            id=option.id if option.id is not None else 0,
                            option_text=option.option_text,
                            cost=option.cost,
                            risk=option.risk,
                            forecast=option.forecast,
                            order_index=option.order_index,
                        )
                        for option in sorted(options, key=lambda x: x.order_index)
                    ],
                )
            )

        return result


def get_decision_by_id(decision_id: int) -> Optional[DecisionResponse]:
    """Get a specific decision scenario by ID."""
    with get_session() as session:
        decision = session.get(Decision, decision_id)
        if decision is None:
            return None

        if decision.id is None:
            return None

        # Get options for this decision
        options_statement = select(DecisionOption).where(DecisionOption.decision_id == decision.id)
        options = session.exec(options_statement).all()

        return DecisionResponse(
            id=decision.id,
            title=decision.title,
            context=decision.context,
            key_metrics=decision.key_metrics,
            ai_ceo_recommendation=decision.ai_ceo_recommendation,
            confidence_level=decision.confidence_level,
            created_at=decision.created_at.isoformat(),
            options=[
                DecisionOptionResponse(
                    id=option.id if option.id is not None else 0,
                    option_text=option.option_text,
                    cost=option.cost,
                    risk=option.risk,
                    forecast=option.forecast,
                    order_index=option.order_index,
                )
                for option in sorted(options, key=lambda x: x.order_index)
            ],
        )


def record_user_choice(choice_data: UserChoiceCreate) -> UserChoiceResponse:
    """Record a user's decision choice."""
    with get_session() as session:
        # Validate decision and option exist
        decision = session.get(Decision, choice_data.decision_id)
        if decision is None:
            raise ValueError(f"Decision with ID {choice_data.decision_id} not found")

        option = session.get(DecisionOption, choice_data.chosen_option_id)
        if option is None:
            raise ValueError(f"Decision option with ID {choice_data.chosen_option_id} not found")

        # Verify option belongs to the decision
        if option.decision_id != choice_data.decision_id:
            raise ValueError("Option does not belong to the specified decision")

        # Create user choice record
        user_choice = UserChoice(**choice_data.model_dump())
        session.add(user_choice)
        session.commit()
        session.refresh(user_choice)

        if user_choice.id is None:
            raise ValueError("Failed to create user choice")

        return UserChoiceResponse(
            id=user_choice.id,
            decision_id=user_choice.decision_id,
            chosen_option_id=user_choice.chosen_option_id,
            user_id=user_choice.user_id,
            timestamp=user_choice.timestamp.isoformat(),
            notes=user_choice.notes,
            decision_title=decision.title,
            chosen_option_text=option.option_text,
        )


def get_user_choices(user_id: str) -> List[UserChoiceResponse]:
    """Get all choices made by a specific user."""
    with get_session() as session:
        # Get user choices
        choices_statement = select(UserChoice).where(UserChoice.user_id == user_id)
        choices = session.exec(choices_statement).all()

        result = []
        for choice in choices:
            if choice.id is None:
                continue

            # Get related decision and option
            decision = session.get(Decision, choice.decision_id)
            option = session.get(DecisionOption, choice.chosen_option_id)

            if decision is not None and option is not None:
                result.append(
                    UserChoiceResponse(
                        id=choice.id,
                        decision_id=choice.decision_id,
                        chosen_option_id=choice.chosen_option_id,
                        user_id=choice.user_id,
                        timestamp=choice.timestamp.isoformat(),
                        notes=choice.notes,
                        decision_title=decision.title,
                        chosen_option_text=option.option_text,
                    )
                )

        # Sort by timestamp descending (most recent first)
        result.sort(key=lambda x: x.timestamp, reverse=True)
        return result


def get_choice_statistics(decision_id: int) -> dict:
    """Get statistics on how users have voted on a decision."""
    with get_session() as session:
        # Get all options for this decision
        options_statement = select(DecisionOption).where(DecisionOption.decision_id == decision_id)
        options = session.exec(options_statement).all()

        # Get all choices for this decision
        choices_statement = select(UserChoice).where(UserChoice.decision_id == decision_id)
        choices = session.exec(choices_statement).all()

        # Count votes per option
        option_votes = {}
        for option in options:
            if option.id is not None:
                option_votes[option.id] = {
                    "option_text": option.option_text,
                    "cost": option.cost,
                    "risk": option.risk,
                    "forecast": option.forecast,
                    "votes": 0,
                }

        # Count the votes
        for choice in choices:
            if choice.chosen_option_id in option_votes:
                option_votes[choice.chosen_option_id]["votes"] += 1

        total_votes = sum(data["votes"] for data in option_votes.values())

        return {"decision_id": decision_id, "total_votes": total_votes, "option_statistics": option_votes}
