#This file is just for routers of the blogs
from typing import List
from fastapi import APIRouter,Depends,status,HTTPException

from .. import database, models, schemas
from .. import oauth2
from sqlalchemy.orm import Session
from ..repository import blog

router = APIRouter(
    prefix="/blog",
    tags=['Blogs']
)
get_db=database.get_db

@router.get('/',response_model=List[schemas.ShowBlog])#Get all the blogs from the database
#In FastAPI, a response model defines: “What data should be returned from your API and in what format”
def all(db:Session = Depends(get_db),current_user:schemas.User=Depends(oauth2.get_current_user)):
    return blog.get_all(db)

@router.post('/',status_code =status.HTTP_201_CREATED)#Adds blogs in the database
#Doc tags:tags=['blogs'] means this decorator will come under blogs section/tag...You can see it in swagger UI
def create(request: schemas.Blog,db:Session = Depends(get_db),current_user:schemas.User=Depends(oauth2.get_current_user)):#FastAPI will:Call get_db()-->Create DB session-->Pass it to db
    return blog.create(request,db)

@router.delete('/{id}',status_code=status.HTTP_204_NO_CONTENT)#delete the blog from the database with id requested
def destroy(id,db:Session = Depends(get_db),current_user:schemas.User=Depends(oauth2.get_current_user)):
    return blog.destroy(id,db)


@router.put('/{id}',status_code=status.HTTP_202_ACCEPTED)#update the blog with the id requested ,from databse 
def update(id,request:schemas.Blog,db:Session = Depends(get_db),current_user:schemas.User=Depends(oauth2.get_current_user)):
    return blog.update(id,request,db)

@router.get('/{id}',status_code=200,response_model=schemas.ShowBlog)# get the blog from the database whose id is requested
def show(id,db:Session = Depends(get_db),current_user:schemas.User=Depends(oauth2.get_current_user)):
    return blog.show(id,db)