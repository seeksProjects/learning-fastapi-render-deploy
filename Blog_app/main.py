from fastapi import FastAPI
from . import models

from .database import engine

app = FastAPI()


from .routers import blog

app.include_router(blog.router)

from .routers import user

app.include_router(user.router)

from .routers import authentication

app.include_router(authentication.router)

models.Base.metadata.create_all(engine)
# the above means
# whenever we are running the server we are going to create all
# the models into our database
# we are creating, migrating all the tables
# whenever we find any models in our code
# let us create them in the database
# BeeKeeper studio, entities are the models in our code


# 3
# from 2 below we come here to 3
# we define our function get_db
# import SessionLocal from .database or database.py
# and assign it to db


# 4
# new_blog is equal to models.py's class Blog
# take the value of request.title and .body and put then into title and body
# of the class Blog repectively
# db.add() , add our new_blog into the database
# difference between request and new_blog
# request is an instance of the schema Blog class
# this class is a structure to hold the users input
# new_blog's models class Blog is a structure to hold the values
# of request and then store in database


# 2
# we are done with our sql
# now we can store the blog information into our database
# we pass db as argument
# define db as an instance of Session
# but Session is sqlachemy and not pydantic
# we import session from sqlalchemy.orm
# we import Depends from fastapi
# Depends converts Session into a pydantic


# 1
# Our next topic
# from a server perspective,
# we are storing the information we recieved from the request body
# into a database using sqlalchemy or ORL


# RETRIEVING DATA FROM OUR DATABASE
"""
@app.get("/blog", response_model=List[schemas.ShowBlog], tags=["blogs"])
def retreive_all(db: Session = Depends(get_db)):
    blogs = db.query(models.Blog).all()
    return blogs
"""

# List was imported from typing

# executes sql query and we get all the blogs


# RELATIONSHIP #
# every blog should belong to a user
# what we want,
# when we fetch the blog we also  see the user who owns the blog
# when we fetch the user we shoulds see the related blogs
# when you define the sqlalchemy model (the table structure)
# then we define the relationship.
# but before that, we need to define the foreign key


# API ROUTING  #
# when the small app is growing
# refactor and managing this app as a bigger app
# in the directory or folder
# when we create a file __init__.py
# so that python recognise the directory or folder as a module
# we have two main routes blogs and users
# how we can extract on different files
# first create a directory
# then create __init__.py file
# create the relevant route files i.e blog.py and user.py
# each files drop the below code
# from fastapi import APIRouter
# router = APIRouter()
# register route on main.py file
# refactoring where all the routes is now available in the router directory

# ADVANTAGES OF ROUTING #
# API ROUTER OPERATORS#
# refactoring 1. tags.
# grouping paths/ routes under one name or tag
# refactoring 2. prefixing

# refactoring 3. BLOG AND USER REPOSITRIES #

# the responsibility of router is
# to give the path and then return something. No function body code,just return

# repositories directory.
# means we are doing something
# so what is happening is
# we create a bunch of functions in repository directory
# in the router directory we create a function, pass the parameters
# return the call function of repositories and pass the arguments

# think of it as logic is in the repository directory. i.e logic for blog
# and the routes are in the route directory. i.e routes/ paths related to (for) user


# LOGIN SYSTEM #
# LOGIN AND VERIFY PASSWORD #
# let us create the route to log in the user with the email and password
# JWt Access Token #
# we need to protect all the routes behind the authentication or JWTtoken
# we only want to access the routes when the user is authenticated

# cd C:/Users/USER/Desktop/jsassistant/Blog

# MOVING THR ROUTES BEHIND AUTHENTICATION #
