from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.schemas.dataset import DatasetCreate, DatasetResponse
from app.db.dependencies import  get_db
from app.crud import dataset as dataset_crud

#Create the router
router = APIRouter(
    prefix="/datasets", #every endpoint in this router starts with /datasets.
    tags= ["Datasets"] #groups these endpoints under Datasets in Swagger UI
)

#creating the dataset
@router.post(
    "/",
    response_model=DatasetResponse,
    status_code=status.HTTP_201_CREATED
)
def create_dataset(
    dataset_data: DatasetCreate,
    db: Session = Depends(get_db)
):
    dataset = dataset_crud.create_dataset(
        db,
        dataset_data
    )

    return dataset

#get all the datasets
@router.get(
    "/",
    response_model=list[DatasetResponse],
    status_code=status.HTTP_200_OK
)
def get_all_datasets(
    db: Session = Depends(get_db)
):
    datasets = dataset_crud.get_all_datasets(db)

    return datasets

#updating the dataset
@router.put(
    "/{dataset_id}",
    response_model = DatasetResponse,
    status_code = status.HTTP_200_OK
)
def update_dataset(
    dataset_id:int,
    dataset_data:DatasetCreate,
    db:Session = Depends(get_db)
):
    dataset = dataset_crud.update_dataset(
        db,
        dataset_id,
        dataset_data
    )

    if dataset is None:
        raise HTTPException(
            status_code = status.HTTP_404_NOT_FOUND,
            detail= "Dataset not found"
        )
    return dataset


#deleting the datasets
@router.delete(
    "/{dataset_id}",
    status_code = status.HTTP_204_NO_CONTENT
)
def delete_dataset(dataset_id:int, db:Session= Depends(get_db)):

    dataset = dataset_crud.delete_dataset(
        db, dataset_id
    )

    if dataset is None:
        raise HTTPException(
            status_code = status.HTTP_404_NOT_FOUND,
            detail= "Dataset not found"
        )
    return None


#get the datset by id

@router.get("/{dataset_id}", response_model = DatasetResponse, status_code = status.HTTP_200_OK)
def get_dataset_by_id(dataset_id: int, db:Session = Depends(get_db)):

    dataset = dataset_crud.get_dataset(db, dataset_id)
    if dataset is None:
        raise HTTPException(
            status_code = status.HTTP_404_NOT_FOUND,
            detail= "Dataset Not Found"
        )

    return dataset