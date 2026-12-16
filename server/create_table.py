from app.db.database import Base, engine

from app.models.dataset import Dataset
from app.models.test_case import TestCase

Base.metadata.create_all(bind=engine)

print("Tables created successfully!")