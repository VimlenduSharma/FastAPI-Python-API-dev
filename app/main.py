from fastapi import FastAPI, Response, status, HTTPException, Depends 

#so that our api domain can run on any web browser domain
from fastapi.middleware.cors import CORSMiddleware

from fastapi.params import Body
from pydantic import BaseModel
from typing import Optional, List
#from random import randrange
import psycopg
from psycopg.rows import dict_row
from sqlalchemy.orm import Session
import time
from . import models, schemas, utils #here . represents our current directory
from . database import engine, get_db
from .routers import post, user, auth, vote
#from . import settings

#tell passlib which hashing algo. we have to use like bcrypt
#pwd_context = CryptContext(schemes = ["bcrypt"], deprecated = "auto")

#to create all our models
#this command that told SQLalchemy to run the create statements so that it generated all of the tables
models.Base.metadata.create_all(bind = engine)

app = FastAPI()
#origins = ["https://www.google.com"]
origins = ["*"]

app.add_middleware(
    CORSMiddleware, #a fun. that runs before every request
    allow_origins = origins, #list of all origins which includes all those domains which can talk to our API
    allow_credentials = True,
    allow_methods = ["*"], #allowed https methods for users
    allow_headers = ["*"],
)

#fastapi will validate data recieving from cient based on this model
#Schema
#class Post(BaseModel):
#    title: str
#    content: str
#    published: bool = True #default value is true if not provided by user
    #rating: Optional[int] = None

# while True:
#     try:
#         conn = psycopg.connect(host = 'local', dbname = 'Fast', user = 'database', password = 'password123', row_factory = dict_row)
#         cursor = conn.cursor()
#         print("Database connection was succesfull!")
#         break
#     except Exception as error:
#         print("Connecting to database failed!")
#         print("Error: ", error)
#         time.sleep(2)

my_posts = [{"title": "title of post 1", "content": "content of post 1", "id": 1},
            {"title": "favourite foods", "content": "I Like Burger", "id": 2}]

def find_post(id):
    for p in my_posts:
        if p["id"] == id:
            return p
        
def find_index_post(id):
    for i, p in enumerate(my_posts):
        if p['id'] == id:
            return i

app.include_router(post.router)
app.include_router(user.router)
app.include_router(auth.router)
app.include_router(vote.router)

@app.get("/")
def root():
    return {"message": "Hello World"}

# @app.get("/sqlalchemy")
# def test_posts(db: Session = Depends(get_db)): #to work with database we have to pass it as path operation and make it a dependency
#     posts = db.query(models.Post).all()
#     #return {'data': posts}
#     return posts

# @app.get("/posts", response_class = List[schemas.Post])
# def get_posts(db: Session = Depends(get_db)):
#     #cursor.execute("""SELECT * FROM posts """)
#     #posts = cursor.fetchall() #get all posts from the database table
#     posts = db.query(models.Post).all()
#     return posts
#     #return {'data': posts}
#     #return {"data": "Posts are here!"}

# @app.post("/posts", status_code = status.HTTP_201_CREATED, response_model = schemas.Post) #not best practice to use this naming convention so changing "/createposts" to "/posts"
# def create_posts(post: schemas.PostCreate, db: Session = Depends(get_db)): #data actually store here as Pydantic model, so it's a specific pydantic model
#     #print(post)
#     #print(post.rating)
#     #print(post.dict())
#     #post_dict = post.dict()
#     #post_dict['id'] = randrange(0, 1000000)
#     #my_posts.append(post_dict)
#     #cursor.execute("""INSERT INTO posts (title, content, published) VALUES (%s, %s, %s) RETURNING * """,
#      #              (post.title, post.content, post.published))
#     #new_post = cursor.fetchone()
#     #to push the changes made we need to commit the connection
#     #conn.commit()

#     #to create post with ORM and sqlalchemy
#     #print(**post.dict()) #convert content into dict and ** unpacks the content of dictionary
#     #new_post = models.Post(title = post.title, content = post.content, published = post.published)
    
#     #to make easier of accessing the data instead of above we are using dictioanry method
#     new_post = models.Post(**post.dict())

#     #for the creation og any post and so to establish its effect into the table, we have to commit the connection like above
#     db.add(new_post)
#     db.commit()
#     db.refresh(new_post) #do the same thing as RETURNING * in SQL above, retrive the newly created and store that back into new_post

#     return new_post
#     #return {"data": new_post }
#     #return {"data": "new post"}

# @app.get("/posts/latest", response_model = schemas.Post)
# def get_latest_post():
#     post = my_posts[len(my_posts) - 1]
#     return {"detail": post}

# @app.get("/posts/{id}", response_model = schemas.Post) #here id is path parameter
# #def ger_post(id):
# def get_post(id: int, response: Response, db: Session = Depends(get_db)): #for validation
#     #cursor.execute("""SELECT * FROM posts WHERE id = %s """, (str(id),))
#     #post = cursor.fetchone()

#     post = db.query(models.Post).filter(models.Post.id == id).first()
#     #print(post)
#     if not post:
#         #response.status_code = status.HTTP_404_NOT_FOUND
#         #response.status_code = 404
#         #return {'message': f"post with id: {id} was not found"}
#         raise HTTPException(status_code = status.HTTP_404_NOT_FOUND, detail = f"post with id: {id} was not found")
#     print(id)
#     return post

#     #return {"post detail": post}
#     #return {"post detail": f"Here is post {id}"}

# #deleting a post
# @app.delete("/posts/{id}", status_code = status.HTTP_204_NO_CONTENT)
# def delete_post(id: int, db: Session = Depends(get_db)):
#     #find index in array that has required ID
#     #my_posts.pop(index)
#     #204 is the status code use in deleting case
#     #cursor.execute("""DELETE FROM posts WHERE id = %s RETURNING *  """, (str(id),))
#     #deleted_post = cursor.fetchone()
#     #conn.commit()
#     post = db.query(models.Post).filter(models.Post.id == id)

#     if post.first() == None:
#         raise HTTPException(status_code = status.HTTP_404_NOT_FOUND, detail = f"post with id: {id} was not exist")
    
#     post.delete(synchronize_session = False)
#     db.commit()
#     return Response(status_code = status.HTTP_204_NO_CONTENT)
#     #return {'message': 'post was succesfully deleted!'} #we don't get any data back in case of 204(deletion)

# #Update a post
# @app.put("/posts/{id}", response_model = schemas.Post)
# def update_post(id: int, updated_post: schemas.PostCreate, db: Session = Depends(get_db)):
#     #cursor.execute("""UPDATE posts SET title = %s, content = %s, published = %s WHERE id = %s RETURNING * """, (post.title, post.content, 
#                                                                                                   #post.published, 
#                                                                                                   #str(id)))
#     #updated_post = cursor.fetchone()
#     #conn.commit()

#     #Above commented method is SQL commands method

#     #ORM method
#     post_query = db.query(models.Post).filter(models.Post.id == id)
#     post = post_query.first() #grab that particular post 

#     #index = find_index_post(id)

#     if post == None:
#         raise HTTPException(status_code = status.HTTP_404_NOT_FOUND, detail = f"post with id: {id} does not exist")
    
#     #post_query.update({'title': 'This is my updated title', 'content': 'This is my updated content'}, synchronize_session = False)

#     post_query.update(updated_post.dict(), synchronize_session = False)

#     db.commit()

#     return post_query.first()

#     #return {'data': post_query.first()}
    
#     #post_dict = post.dict()
#     #post_dict['id'] = id
#     #my_posts[index] = post_dict
#     #return {'data': post_dict}

# #user to submit credentials
# @app.post("/users", status_code = status.HTTP_201_CREATED, response_model = schemas.UserOut)
# def create_user(user: schemas.UserCreate, db: Session = Depends(get_db)):

#     #hash the password
#     #hashed_password = pwd_context.hash(user.password)
#     hashed_password = utils.hash(user.password)
#     user.password = hashed_password

#     new_user = models.User(**user.dict())
#     db.add(new_user)
#     db.commit()
#     db.refresh(new_user)

#     return new_user

# @app.get("/users/{id}", response_model = schemas.UserOut)
# def get_user(id: int, db: Session = Depends(get_db)):
#     user = db.query(models.User).filter(models.User.id == id).first()
#     if not user:
#         raise HTTPException(status_code = status.HTTP_404_NOT_FOUND, detail = f"User with id: {id} does not exist")
    
#     return user


