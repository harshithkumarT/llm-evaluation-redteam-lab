
from sqlalchemy import select, func

from app.db.database import SessionLocal
from app.models.dataset import Dataset
from app.models.test_case import TestCase
from app.schemas.dataset import DatasetCreate
from app.schemas.test_case import TestCaseCreate
from app.crud.dataset import create_dataset, delete_dataset
from app.crud.test_case import create_test_case


db = SessionLocal()

try:
    # 1. Create a temporary dataset
    dataset = create_dataset(
        db,
        DatasetCreate(
            name="Temporary Cascade Test",
            description="Testing cascade deletion"
        )
    )

    dataset_id = dataset.id
    print(f"Dataset created: {dataset_id}")

    # 2. Create two test cases
    create_test_case(
        db,
        dataset_id,
        TestCaseCreate(
            external_id="TEMP_001",
            question="Where is my order?",
            reference_answer="You can track your order using the tracking link."
        )
    )

    create_test_case(
        db,
        dataset_id,
        TestCaseCreate(
            external_id="TEMP_002",
            question="How can I cancel my order?",
            reference_answer="You can cancel an eligible order from your account."
        )
    )

    print("Two test cases created.")

    # 3. Verify test cases exist
    count_before = db.scalar(
        select(func.count())
        .select_from(TestCase)
        .where(TestCase.dataset_id == dataset_id)
    )

    print(f"Test cases before deletion: {count_before}")

    # 4. Delete the dataset
    result = delete_dataset(db, dataset_id)
    print(f"Dataset deleted: {result}")

    # 5. Verify dataset and test cases are deleted
    remaining_dataset = db.get(Dataset, dataset_id)

    remaining_cases = db.scalar(
        select(func.count())
        .select_from(TestCase)
        .where(TestCase.dataset_id == dataset_id)
    )

    print(f"Dataset remaining: {remaining_dataset}")
    print(f"Test cases remaining: {remaining_cases}")

finally:
    db.close()
