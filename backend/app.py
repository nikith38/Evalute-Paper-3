from fastapi import FastAPI,Depends
from fastapi.responses import JSONResponse
import models
from db import SessionLocal,engine
import crud
from rag_handler import rag_query

from fastapi.middleware.cors import CORSMiddleware
origins = [
    "http://localhost.tiangolo.com",
    "https://localhost.tiangolo.com",
    "http://localhost",
    "http://localhost:8501",
]

app=FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def get_db():
        session=SessionLocal()
        yield session


@app.post('/auth/register')
def register_user(new_user:models.User,db=Depends(get_db)):
    status=crud.add_user(db,new_user)
    if status==200:
        return JSONResponse(status_code=200,content="User registration done successfully")

@app.get('/all_users')
def get_users(db=Depends(get_db)):
    return crud.get_all_users(db)

@app.post('/query')
def query(query):
    print(type(query))
    #return {"response ":rag_query(query)}