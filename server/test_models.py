from app.db.database import Base
from app.models import Dataset, TestCase

# Check registered tables
print(Base.metadata.tables.keys())

# Check foreign key
foreign_keys = TestCase.__table__.foreign_keys

for fk in foreign_keys:
    print("Foreign key:", fk.target_fullname)

# Check unique constraints
for constraint in TestCase.__table__.constraints:
    if constraint.__class__.__name__ == "UniqueConstraint":
        print("Unique constraint:", constraint.columns.keys())

# Check relationship
print("Dataset relationship:", Dataset.test_cases.property)
print("TestCase relationship:", TestCase.dataset.property)