from fastapi import FastAPI,Depends,HTTPException,status
from pydantic import BaseModel
from pydantic_settings import BaseSettings
from fastapi.params import Body
from typing import Optional,List
from random import randrange
from .config import settings
import psycopg
from psycopg.rows import dict_row
from fastapi.middleware.cors import CORSMiddleware
from . import models,schemas,utils
from .database import engine, SessionLocal
from sqlalchemy.orm import Session
from .router import users,post,auth,votes


# hashing algorithhm
models.Base.metadata.create_all(bind=engine)





app = FastAPI()  
# fast api is a class that we imported that we load on the app as an instance.

# db is for database

# dependency

# while True:    
#     try:
#         conn = psycopg.connect(
#             host = "localhost",
#             dbname = "postgres",
#             user = "postgres",
#             password = "6565828",
#             row_factory = dict_row
#         )

#         cursor = conn.cursor()
#         print("The running was successful")
#         break
#     except Exception as error:
#         print("The error is",error)
#         time.sleep(2)    

# my_post = [{"title": "title of post","content": "content of post","id":1},{"title": "favorite food","content": "Food content","id":2}]    
origins = ["*"]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
        

 
# @app.get("/")
# # path operation
# # the decororator is wused to get a method onto our app that method is the "get method"

# async def main():
#     return {"message": "welcome to my api"}
# #This is what i want my pagw to show when i enterinto this environment


app.include_router(post.router)
app.include_router(users.router)
app.include_router(auth.router)

app.include_router(votes.router) 

# @app.get("/posts")
# def get_posts():
#     cursor.execute("""SELECT * FROM postes """)
#     posts = cursor.fetchall()
    
#     return {"data": posts}
#     #why is that if i use a comma the usernames comes first
@app.get("/")
def say_hello():
    return{"say" : "Hello world"}

# @app.post("/posts")
# def create_posts(postes: Post):
#     try:
#         cursor.execute("""INSERT INTO postes (title,content,published) VALUES (%s,%s,%s) RETURNING * """,(postes.title,postes.content,postes.published))

#         post = cursor.fetchone()
#         conn.commit()
#     # post_dict = post.dict()
#     # post_dict['id'] = randrange(0,1000000)
#     # # return{"data": post}
#     # my_post.append(post_dict)
#         print("successfully added to my database")
#         return {"data": post}
#     except Exception as error:
#         print("Not added to database")
#         print("Error is",error)    
# # title,content both are strings and it is compulsory that is a  validation system
# # the pydantic BaseModel is used for validation

# def find_post(id):
#     for p in my_post:
#         if p["id"] == id:
#             return p


# # Notes.bc
# @app.get("/posts/{id}")
# def get_post(id: int):
#     cursor.execute("""SELECT * FROM postes WHERE id = %s """,((id),))
#     test_post = cursor.fetchone()
#     # print(test_post)
#     # post = find_post(id)
#     return{"post_detail": test_post}

# @app.delete("/posts/{id}")
# def delete_post(id : int):
#     cursor.execute(""" DELETE FROM postes WHERE id = %s RETURNING *""",(str(id),)) 
#     deleted = cursor.fetchone()
#     conn.commit()
#     return {"data" : deleted}





