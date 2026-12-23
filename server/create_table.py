from app.db.database import Base, engine
import app.models

from app.models.dataset import Dataset
from app.models.test_case import TestCase

Base.metadata.create_all(bind=engine)

print("database  created successfully!")