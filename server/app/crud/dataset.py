from sqlalchemy.orm import Session

from app.models.dataset import Dataset
from app.schemas.dataset import DatasetCreate
from sqlalchemy import select

def create_dataset( db:Session,dataset_data : DatasetCreate) -> Dataset:
    dataset = Dataset(**dataset_data.model_dump())

    db.add(dataset)
    db.commit()
    db.refresh(dataset)

    return dataset


def get_dataset(db:Session, dataset_id : int)->Dataset | None:

    statement = select(Dataset).where(Dataset.id == dataset_id)

    return db.scalars(statement).first()



def get_all_datasets(db:Session)-> Dataset | None:

    datasets = select(Dataset)

    return list(db.scalars(datasets).all())


def update_dataset(db:Session, dataset_id: int, dataset: DatasetCreate)-> Dataset | None:
    statement = select(Dataset).where(Dataset.id == dataset_id)
    data_set = db.scalars(statement).first()

    if data_set is None :
        return None

    data_set.name = dataset.name
    data_set.description = dataset.description

    db.commit()
    db.refresh(data_set)

    return data_set

def delete_dataset(db:Session, dataset_id: int)-> bool:
    statement = select(Dataset).where(Dataset.id == dataset_id)

    data_set = db.scalars(statement).first()

    if data_set is None:
        return False

    db.delete(data_set)

    db.commit()

    return True