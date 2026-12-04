from fastapi import FastAPI
from typing import Optional
from pydantic import BaseModel



app=FastAPI()           #instance

@app.get('/')           #decorator
def index():            #function
    return {'data': {'name':'Sarthak'}}

@app.get('/about')#<-----here /about is Path. And the func like get(),post(),put() are operations.
#So these Operations are on the path
def about():
    return {'data': 'about page'}

@app.get('/blog')#----> give request in URL as (...8000/blog?limit=10&published=true)
def index(limit=10,published:bool=True,sort:Optional[str]=None):
    if published:
        return {'data':f'{limit} Published blogs from the db'}
    else:
        return {'data':f'{limit} blogs from the db'}

#@app.get('/blog/{id}')#Dynamic routing--->here we can take {id} as number/str but in the form of string ie in "" in URL
#def show(id):
    #fetch blog with id = id
 #   return {'data': id }

@app.get('/blog/{id}')
def show(id:int):           #here id will be of int type
    #fetch blog with id = id
    return {'data': id }

#@app.get('/blog/unpublished')
#def unpublished():  #-->this will return an error ,cause fastapi reads line by line
#and before this get(/blog) operation there is previous get(/blog) operation taking only integer values  
#But if @app.get('/blog/{id}') is after @app.get('/blog/unpublished') then both can run ,as if request in url is '/blog/unpublished'
#then @app.get('/blog/unpublished') will run if request in url is '/blog/123' then @app.get('/blog/{id}') will run 
#    return {'data': 'all unpublished blogs' }

#-------------------------------------------------------------------------------
#REquest Body

class Blog(BaseModel):
    title:str
    body:str
    published :Optional[bool]


@app.post('/blog')
def create_blog(blog:Blog):
    return {'data':f"Blog is created with title as {blog.title}"}