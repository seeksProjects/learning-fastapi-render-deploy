from fastapi import Depends, HTTPException, status
from jose import jwt, JWTError
from . import schemas
from .token import SECRET_KEY, ALGORITHM
from fastapi.security import OAuth2PasswordBearer
from . import token  # Make sure this points correctly to your token helper file

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")


def get_current_user(data: str = Depends(oauth2_scheme)):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )

    # 💡 Make sure this whole block has identical indentation levels!
    return token.verify_token(data, credentials_exception)
