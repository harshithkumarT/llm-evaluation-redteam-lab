
from sqlalchemy.orm import Session
from sqlalchemy import select

from app.models.test_case import TestCase
from app.schemas.test_case import TestCaseCreate


def create_test_case(
    db: Session,
    dataset_id: int,
    test_case_data: TestCaseCreate
) -> TestCase:

    test_case = TestCase(
        dataset_id=dataset_id,
        **test_case_data.model_dump()
    )

    db.add(test_case)
    db.commit()
    db.refresh(test_case)

    return test_case

def get_test_case_by_id(db:Session, test_case_id:int)-> TestCase | None:
    statement = select(TestCase).where(TestCase.id == test_case_id)

    return db.scalars(statement).first()

def get_all_test_cases(db:Session) ->list[TestCase]:
    statement = select(TestCase)

    test_cases = db.scalars(statement).all()

    return list(test_cases)


def update_test_case(db:Session, test_cas_id: int , question: str)-> TestCase | None:
    statement = select(TestCase).where(TestCase.id == test_cas_id)

    test_case = db.scalars(statement).first()

    if test_case is None:
        return None

    test_case.question = question
 
    db.commit()
    db.refresh(test_case)

    return test_case



def delete_test_case(db:Session, test_case_id:int ) -> bool:

    statement = select(TestCase).where(TestCase.id == test_case_id)

    test_case = db.scalars(statement).first()

    if test_case is None :
        return False

    db.delete(test_case)

    db.commit()

    return True




#this function returns list of testcase in one dataset id 

def get_test_cases(
    db: Session,
    dataset_id: int
) -> list[TestCase]:

    statement = select(TestCase).where(
        TestCase.dataset_id == dataset_id
    )

    test_cases = db.scalars(statement).all()

    return list(test_cases)




    



    
