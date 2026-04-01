from fastapi import FastAPI

app=FastAPI()           #instance

@app.get('/')           #decorator
def index():            #function
    return {'data': {'name':'Sarthak'}}

@app.get('/about')
def about():
    return {'data': 'about page'}