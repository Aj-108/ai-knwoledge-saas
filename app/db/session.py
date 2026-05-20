from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.core.config import settings

# Creates DB connection manager.
engine = create_engine(settings.DATABASE_URL) 

# Creates DB sessions.
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine,
)


# bind to let session maker to know which engine to use for database connections
# autocommit=False to prevent automatic commits after each statement, giving you control over when to commit transactions
# autoflush=False to prevent automatic flushing of changes to the database before queries, allowing you to control when changes are sent to the database