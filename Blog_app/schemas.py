from pydantic import BaseModel
from typing import List, Optional

# this to is a model
# but the lingo is pydantic schema instead of model
# and the model here (schema) is the structure in which the user would input
# data andd input is part of the request to the server


class Blog(BaseModel):
    title: str
    body: str


# 1. Base properties shared everywhere
class UserBase(BaseModel):
    name: str
    email: str

    model_config = {"from_attributes": True}


# 2. What we EXPECT when a user is registering or updating (Request Schema)
class UserCreate(UserBase):
    password: str  # <-- We strictly require the password here!


# 3. What we SAFELY return to the public frontend (Response Schema)
class ShowUser(UserBase):
    blogs: List[Blog] = []
    model_config = {
        "from_attributes": True  # 💡 Essential for nested relationship formatting
    }

    # It inherits name and email from UserBase, but completely hides password!
    pass


# here is the model or schema for our response
class ShowBlog(Blog):
    creator: UserBase  # instead of ShowUser

    model_config = {
        "from_attributes": True  # 💡 Essential for nested relationship formatting
    }


class login(BaseModel):
    username: str
    password: str


class Token(BaseModel):
    access_token: str
    token_type: str


class TokenData(BaseModel):
    username: Optional[str] = None
