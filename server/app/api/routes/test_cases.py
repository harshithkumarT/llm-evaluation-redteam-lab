from fastapi import APIRouter, status, HTTPException, Depends
from sqlalchemy.orm import Session
from app.db.dependencies import get_db
from app.schemas.test_case import TestCaseCreate, TestCaseResponse
from app.crud import test_case as test_case_crud
from app.crud import dataset as dataset_crud

router = APIRouter(
    prefix="/datasets/{dataset_id}/test-cases",
    tags=["Test cases"]
)

#creating an test case
@router.post(
    "/",
    status_code = status.HTTP_201_CREATED,
    response_model = TestCaseResponse
)
def create_test_case(
    dataset_id:int,
    test_case_data:TestCaseCreate,
    db:Session= Depends(get_db)
)-> TestCaseResponse:
    dataset = dataset_crud.get_dataset(db, dataset_id)

    if dataset is None:
        raise HTTPException(
            status_code = status.HTTP_404_NOT_FOUND,
            detail = "Dataset is not found"
        )

    test_case = test_case_crud.create_test_case(
        db, dataset_id,
        test_case_data
    )
    return test_case

#get all the test cases in one dataset id
@router.get("/",status_code = status.HTTP_200_OK, response_model = list[TestCaseResponse])
def get_all_test_cases(dataset_id:int, db : Session = Depends(get_db)):
    isDatasetIdExist = dataset_crud.get_dataset(db, dataset_id)

    if isDatasetIdExist is None:
        raise HTTPException(
            status_code = status.HTTP_404_NOT_FOUND,
            detail = "Dataset is not found"
        )

    test_cases = test_case_crud.get_test_cases(db, dataset_id)

    return test_cases


test_case_router = APIRouter(
    prefix = "/test-cases",
    tags = ["Test Cases"]
)

#get one test case
@test_case_router.get(
    "/{test_case_id}",
    response_model = TestCaseResponse,
    status_code = status.HTTP_200_OK
)
def get_test_case(
    test_case_id: int,
    db: Session = Depends(get_db)
):
    test_case = test_case_crud.get_test_case_by_id(
        db, test_case_id
    )

    if test_case is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Test case not found"
        )

    return test_case

#update the test-case
@test_case_router.put(
    "/{test_case_id}",
    response_model = TestCaseResponse,
    status_code = status.HTTP_200_OK
)
def update_test_case(
    test_case_id:int,
    test_case_data: TestCaseCreate,
    db:Session= Depends(get_db)
):
    test_case = test_case_crud.update_test_case(
        db, test_case_id, test_case_data.question
    )
    if test_case is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Test case not found"
        )
    return test_case


@test_case_router.delete(
    "/{test_case_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def delete_test_case(
    test_case_id: int,
    db: Session = Depends(get_db)
):
    is_deleted = test_case_crud.delete_test_case(
        db, test_case_id
    )

    if not is_deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Test case not found"
        )

    return None

    