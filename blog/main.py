#schemas.py → request/response structure
#models.py  → database tables
#main.py    → API logic
#database.py→ DB connection
#-------------------------------------------------------------------------------
#from typing import List
from fastapi import FastAPI,Depends,status,Response,HTTPException

from ..app.blog.routers import blog, user

from ..app.blog import models
#from pydantic import BaseModel
from ..app.blog import schemas
from ..app.blog.database import engine,get_db
#from sqlalchemy.orm import Session
#from .hashing import Hash
from ..app.blog.routers import authentication



app=FastAPI()


models.Base.metadata.create_all(engine)#“Create all tables defined in models.py inside the database”

app.include_router(authentication.router)
app.include_router(blog.router)#It includes the all operator from blog file present in routers folder 
app.include_router(user.router)#It includes the all operator from user file present in routers folder 


##this get_db() is presnt in database file
# def get_db():
#     db = SessionLocal()#Creates a new database session
#     try:
#         yield db     #Sends this db to your API function
#     finally:
#         db.close()   #Closes DB after request (very important)

#Creating the blogs
# @app.post('/blog',status_code =status.HTTP_201_CREATED,tags=['blogs'])#Adds blogs in the database
# #Doc tags:tags=['blogs'] means this operator will come under blogs section/tag...You can see it in swagger UI
# def create(request: schemas.Blog,db:Session = Depends(get_db)):#FastAPI will:Call get_db()-->Create DB session-->Pass it to db
#     new_blog = models.Blog(title=request.title, body=request.body,user_id=1)
#     db.add(new_blog)
#     db.commit()
#     db.refresh(new_blog)
#     return new_blog

# @app.delete('/blog/{id}',status_code=status.HTTP_204_NO_CONTENT,tags=['blogs'])#delete the blog from the database with id requested
# def destroy(id,db:Session = Depends(get_db)):
#   blog= db.query(models.Blog).filter(models.Blog.id == id)
#   if not blog.first():
#       raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"Blog with the id {id} Not found")
#   blog.delete(synchronize_session=False)
#   db.commit()
#   return 'done'


# @app.put('/blog/{id}',status_code=status.HTTP_202_ACCEPTED,tags=['blogs'])#update the blog with the id requested ,from databse 
# def update(id,request:schemas.Blog,db:Session = Depends(get_db)):
#     blog=db.query(models.Blog).filter(models.Blog.id == id)
#     if not blog.first():
#         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"Blog with the id {id} Not found")
#     blog.update(request.dict())#update method expects dictionary
#     db.commit()
#     return 'updated'


# # @app.get('/blog',response_model=List[schemas.ShowBlog],tags=['blogs'])#Get all the blogs from the database
# # #In FastAPI, a response model defines: “What data should be returned from your API and in what format”
# # def all(db:Session = Depends(get_db)):
# #     blogs = db.query(models.Blog).all()
# #     return blogs

# @app.get('/blog/{id}',status_code=200,response_model=schemas.ShowBlog,tags=['blogs'])# get the blog from the database whose id is requested
# def show(id,response:Response,db:Session = Depends(get_db)):
#     blog = db.query(models.Blog).filter(models.Blog.id == id).first()
#     if not blog:
#         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"Blog with the id {id} is not available")
#         #response.status_code=status.HTTP_404_NOT_FOUND
#         #return {'detail':f"Blog with the id {id} is not available"}
#     return blog
#-------------------------------------------------------------------------------------




#Creating the User
# @app.post('/user',response_model=schemas.ShowUser,tags=['users'])
# def create_user(request:schemas.User,db:Session = Depends(get_db)):
    
#     new_user = models.User(name=request.name,email=request.email,password=Hash.bcrypt(request.password))
#     db.add(new_user)
#     db.commit()
#     db.refresh(new_user)
#     return new_user

# #Show User
# @app.get('/user/{id}',response_model=schemas.ShowUser,tags=['users'])
# def get_user(id:int,db:Session = Depends(get_db)):
#     user=db.query(models.User).filter(models.User.id==id).first()
#     if not user:
#         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"User with the id {id} is not available")

#     return user










#------------------------------------------------------------------





#class Blog(BaseModel):#Always import BaseModel and use it here for request body
#    title:str
#    body:str

#@app.post('/blog')
#def create(request:Blog):# here request body is from model Blog(Generally presnt in scehmas)
#    return request