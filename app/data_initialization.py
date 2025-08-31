from app.database import get_session
from app.models import Decision
from app.mock_data import populate_mock_decisions
from sqlmodel import select


def initialize_data():
    """Initialize the database with mock data if it's empty."""
    with get_session() as session:
        # Check if we already have decisions
        statement = select(Decision)
        existing_decisions = session.exec(statement).first()

        if existing_decisions is None:
            populate_mock_decisions()
            # Successfully populated database with decision scenarios
        else:
            # Database already contains decision scenarios
            pass


if __name__ == "__main__":
    # Allow running this module directly for manual initialization
    initialize_data()
