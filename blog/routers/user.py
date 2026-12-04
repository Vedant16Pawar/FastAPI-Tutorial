#This file is just for routers of the Users
from fastapi import APIRouter,Depends,status,HTTPException

from .. import database, models
from .. import schemas
from sqlalchemy.orm import Session
from ..hashing import Hash
from ..repository import user

router = APIRouter(
    prefix="/user",#It automatically prefix /user in the path
    tags=['Users']
)
get_db=database.get_db


#Creating the User
@router.post('/',response_model=schemas.ShowUser)
def create_user(request:schemas.User,db:Session = Depends(get_db)):
    return user.create(request,db)

#Show User
@router.get('/{id}',response_model=schemas.ShowUser)
def get_user(id:int,db:Session = Depends(get_db)):
    return user.show(id,db)
