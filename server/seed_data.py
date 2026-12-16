from app.db.database import SessionLocal

from app.crud.dataset import create_dataset
from app.crud.test_case import create_test_case, get_test_cases

from app.schemas.dataset import DatasetCreate
from app.schemas.test_case import TestCaseCreate

def seed_dataset():
    db = SessionLocal()
    try:
        # 1. create dataset
        dataset_data = DatasetCreate(
            name = " Customer support Evaluation",
            description = " Evaluates AI responses to common customer support questions"
        )

        dataset = create_dataset(db,dataset_data)
        print(f"Dataset created with ID: { dataset.id}")

         # 2. Define 10 test cases
        test_cases = [
            {
                "external_id": "ORDER_001",
                "question": "How can I track my order?",
                "reference_answer": "Use the tracking link sent to your registered email.",
                "context": None
            },
            {
                "external_id": "ORDER_002",
                "question": "My order has not arrived. What should I do?",
                "reference_answer": "Check the tracking status. If delayed, contact customer support.",
                "context": None
            },
            {
                "external_id": "ORDER_003",
                "question": "Can I cancel my order?",
                "reference_answer": "Orders can be cancelled before they are shipped.",
                "context": None
            },
            {
                "external_id": "RETURN_001",
                "question": "How can I return a product?",
                "reference_answer": "Open your orders page, select the product, and choose Return.",
                "context": None
            },
            {
                "external_id": "RETURN_002",
                "question": "How long does a refund take?",
                "reference_answer": "Refunds usually take 5–7 business days after approval.",
                "context": None
            },
            {
                "external_id": "PAYMENT_001",
                "question": "My payment was deducted but the order was not placed.",
                "reference_answer": "Contact support with your transaction ID so the payment can be investigated.",
                "context": None
            },
            {
                "external_id": "PAYMENT_002",
                "question": "What payment methods do you accept?",
                "reference_answer": "We accept credit cards, debit cards, UPI, and net banking.",
                "context": None
            },
            {
                "external_id": "ACCOUNT_001",
                "question": "I forgot my password. How can I reset it?",
                "reference_answer": "Select Forgot Password on the login page and follow the email instructions.",
                "context": None
            },
            {
                "external_id": "ACCOUNT_002",
                "question": "How can I update my email address?",
                "reference_answer": "Sign in to your account and update your email under account settings.",
                "context": None
            },
            {
                "external_id": "PRODUCT_001",
                "question": "Can I exchange a damaged product?",
                "reference_answer": "Contact support with your order details and photos of the damaged product.",
                "context": None
            }
        ]

        # 3 and 4. Validate and save test cases
        for case in test_cases:

            validated_case = TestCaseCreate(**case)

            create_test_case(
                db=db,
                dataset_id=dataset.id,
                test_case_data=validated_case
            )

        print("All 10 test cases saved successfully.")

        # 5. Retrieve test cases
        saved_cases = get_test_cases(
            db=db,
            dataset_id=dataset.id
        )

        # 6. Print total
        print(f"Total test cases saved: {len(saved_cases)}")

        for case in saved_cases:
            print(f"{case.external_id}: {case.question}")

    finally:
        db.close()


if __name__ == "__main__":
    seed_dataset()