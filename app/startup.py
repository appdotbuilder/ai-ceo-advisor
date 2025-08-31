from app.database import create_tables
from app.data_initialization import initialize_data
import app.dashboard


def startup() -> None:
    # this function is called before the first request
    create_tables()
    initialize_data()
    app.dashboard.create()
