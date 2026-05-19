from sqlalchemy import Column, Integer, String, ForeignKey
from .database import Base
from sqlalchemy.orm import relationship

# NOte models.
# SQL Alchemy models are called models
# think of models as a certain way to structure information
# so that it can be recieved and sent structuredly
# import Base and the other import both combine to give up our model
# also the model here would be the structure in which the data received by
# the server from the user request would be stored in. in blog.db


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)  # <--- Make sure this is exactly "name"
    email = Column(String, unique=True, index=True)
    password = Column(String)
    blogs = relationship("Blog", back_populates="creator")


class Blog(Base):
    __tablename__ = "blogs"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String)
    body = Column(String)
    user_id = Column(Integer, ForeignKey("users.id"))
    creator = relationship("User", back_populates="blogs")
    # class Blog(Base) is the sqlalchemy model
    # and this linke is the relationship defined
    # remember we said when we fetch the blog we want
    # to see who owns the blog
    # hence the creator line (line 31)


# one model classBlog(Base):
# is connected to a table called __tablename__ = 'blogs'
# then we define the id, title and body
# our model Blog is an extension of datasae.py's Base

# cd C:/Users/USER/Desktop/jsassistant/Blog
