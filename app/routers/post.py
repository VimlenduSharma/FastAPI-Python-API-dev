from fastapi import FastAPI, Response, status, HTTPException, Depends, APIRouter
#double dot used to import from the above of current directory
from .. import models, schemas, oauth2
from sqlalchemy.orm import Session
from ..database import get_db
from typing import List, Optional
from sqlalchemy import func

router = APIRouter(
    #to remove all the /posts written in decorators to be less hectic do this
    prefix = "/posts",
    tags = ['Posts'] #to group the requests into categories
)

my_posts = [{"title": "title of post 1", "content": "content of post 1", "id": 1},
            {"title": "favourite foods", "content": "I Like Burger", "id": 2}]

@router.get("/sqlalchemy")
def test_posts(db: Session = Depends(get_db)): #to work with database we have to pass it as path operation and make it a dependency
    posts = db.query(models.Post).all()
    #return {'data': posts}
    return posts

@router.get("/", response_model = List[schemas.PostOut])
def get_posts(db: Session = Depends(get_db), current_user: int = Depends(oauth2.get_current_user), limit: int = 10, skip: int = 0, 
              search: Optional[str] = ""):
    #cursor.execute("""SELECT * FROM posts """)
    #posts = cursor.fetchall() #get all posts from the database table
    #posts = db.query(models.Post).all()
    #posts = db.query(models.Post).all()
    #posts = db.query(models.Post).filter(models.Post.title.contains(search)).limit(limit).offset(skip).all() 

    #to apply left join (outer join) through sqlalchemy
    posts = db.query(models.Post, func.count(models.Vote.post_id).label("votes")).join(models.Vote, models.Vote.post_id == models.Post.id, isouter = True).group_by(models.Post.id).filter(models.Post.title.contains(search)).limit(limit).offset(skip).all()

    return posts
    #return {'data': posts}
    #return {"data": "Posts are here!"}

@router.post("/", status_code = status.HTTP_201_CREATED, response_model = schemas.Post) #not best practice to use this naming convention so changing "/createposts" to "/posts"
def create_posts(post: schemas.PostCreate, db: Session = Depends(get_db), current_user: int = Depends(
    oauth2.get_current_user #this fn. have this dependency which forces the user to be logged in before creating any post
)): #data actually store here as Pydantic model, so it's a specific pydantic model
    #print(post)
    #print(post.rating)
    #print(post.dict())
    #post_dict = post.dict()
    #post_dict['id'] = randrange(0, 1000000)
    #my_posts.append(post_dict)
    #cursor.execute("""INSERT INTO posts (title, content, published) VALUES (%s, %s, %s) RETURNING * """,
     #              (post.title, post.content, post.published))
    #new_post = cursor.fetchone()
    #to push the changes made we need to commit the connection
    #conn.commit()

    #to create post with ORM and sqlalchemy
    #print(**post.dict()) #convert content into dict and ** unpacks the content of dictionary
    #new_post = models.Post(title = post.title, content = post.content, published = post.published)
    
    #to make easier of accessing the data instead of above we are using dictioanry method

    #for the creation og any post and so to establish its effect into the table, we have to commit the connection like above
    #print(current_user.email)
    new_post = models.Post(owner_id = current_user.id,  **post.dict())
    db.add(new_post)
    db.commit()
    db.refresh(new_post) #do the same thing as RETURNING * in SQL above, retrive the newly created and store that back into new_post

    return new_post
    #return {"data": new_post }
    #return {"data": "new post"}

@router.get("/latest", response_model = schemas.Post)
def get_latest_post():
    post = my_posts[len(my_posts) - 1]
    return {"detail": post}

@router.get("/{id}", response_model = schemas.PostOut) #here id is path parameter
#def ger_post(id):
def get_post(id: int, response: Response, db: Session = Depends(get_db), current_user: int = Depends(oauth2.get_current_user)): #for validation
    #cursor.execute("""SELECT * FROM posts WHERE id = %s """, (str(id),))
    #post = cursor.fetchone()

    #post = db.query(models.Post).filter(models.Post.id == id).first()
    post = db.query(models.Post, func.count(models.Vote.post_id).label("votes")).join(models.Vote, models.Vote.post_id == models.Post.id, isouter = True).group_by(models.Post.id).first()
    #print(post)
    if not post:
        #response.status_code = status.HTTP_404_NOT_FOUND
        #response.status_code = 404
        #return {'message': f"post with id: {id} was not found"}
        raise HTTPException(status_code = status.HTTP_404_NOT_FOUND, detail = f"post with id: {id} was not found")
    print(id)
    return post

    #return {"post detail": post}
    #return {"post detail": f"Here is post {id}"}

#deleting a post
@router.delete("/{id}", status_code = status.HTTP_204_NO_CONTENT)
def delete_post(id: int, db: Session = Depends(get_db), current_user: int = Depends(oauth2.get_current_user)):
    #find index in array that has required ID
    #my_posts.pop(index)
    #204 is the status code use in deleting case
    #cursor.execute("""DELETE FROM posts WHERE id = %s RETURNING *  """, (str(id),))
    #deleted_post = cursor.fetchone()
    #conn.commit()
    post_query = db.query(models.Post).filter(models.Post.id == id)

    post = post_query.first()

    if post == None:
        raise HTTPException(status_code = status.HTTP_404_NOT_FOUND, detail = f"post with id: {id} was not exist")
    
    if post.owner_id != current_user.id:
        raise HTTPException(status_code = status.HTTP_403_FORBIDDEN, detail = "Not authorized to perform requested action")
    
    post_query.delete(synchronize_session = False)
    db.commit()
    return Response(status_code = status.HTTP_204_NO_CONTENT)
    #return {'message': 'post was succesfully deleted!'} #we don't get any data back in case of 204(deletion)

#Update a post
@router.put("/{id}", response_model = schemas.Post)
def update_post(id: int, updated_post: schemas.PostCreate, db: Session = Depends(get_db), 
                current_user: int = Depends(oauth2.get_current_user)):
    #cursor.execute("""UPDATE posts SET title = %s, content = %s, published = %s WHERE id = %s RETURNING * """, (post.title, post.content, 
                                                                                                  #post.published, 
                                                                                                  #str(id)))
    #updated_post = cursor.fetchone()
    #conn.commit()

    #Above commented method is SQL commands method

    #ORM method
    post_query = db.query(models.Post).filter(models.Post.id == id)
    post = post_query.first() #grab that particular post 

    #index = find_index_post(id)

    if post == None:
        raise HTTPException(status_code = status.HTTP_404_NOT_FOUND, detail = f"post with id: {id} does not exist")
    
    if post.owner_id != current_user.id:
        raise HTTPException(status_code = status.HTTP_403_FORBIDDEN, detail = "Not authorized to perform requested action")
    
    #post_query.update({'title': 'This is my updated title', 'content': 'This is my updated content'}, synchronize_session = False)

    post_query.update(updated_post.dict(), synchronize_session = False)

    db.commit()

    return post_query.first()

    #return {'data': post_query.first()}
    
    #post_dict = post.dict()
    #post_dict['id'] = id
    #my_posts[index] = post_dict
    #return {'data': post_dict}

