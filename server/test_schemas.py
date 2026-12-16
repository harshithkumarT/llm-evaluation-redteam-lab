from pydantic import ValidationError

from app.schemas.dataset import DatasetCreate
from app.schemas.test_case import TestCaseCreate


def test_empty_dataset_name():
    try:
        DatasetCreate(name="")
    except ValidationError:
        print("PASS: Empty dataset name rejected")


def test_missing_question():
    try:
        TestCaseCreate(
            external_id="ORDER_001",
            reference_answer="Use the tracking link."
        )
    except ValidationError:
        print("PASS: Missing question rejected")


def test_empty_external_id():
    try:
        TestCaseCreate(
            external_id="",
            question="Where is my order?",
            reference_answer="Check your tracking link."
        )
    except ValidationError:
        print("PASS: Empty external ID rejected")


def test_empty_question():
    try:
        TestCaseCreate(
            external_id="ORDER_001",
            question="",
            reference_answer="Check your tracking link."
        )
    except ValidationError:
        print("PASS: Empty question rejected")


def test_empty_reference_answer():
    try:
        TestCaseCreate(
            external_id="ORDER_001",
            question="Where is my order?",
            reference_answer=""
        )
    except ValidationError:
        print("PASS: Empty reference answer rejected")


test_empty_dataset_name()
test_missing_question()
test_empty_external_id()
test_empty_question()
test_empty_reference_answer()