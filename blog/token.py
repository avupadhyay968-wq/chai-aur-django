from datetime import datetime, timedelta
from typing import Optional
import os
from jose import JWTError, jwt

secretkey = os.getenv("SECRET_KEY", "thisisthesecretkey")
algorithm = "HS256"

def create_access_token(data: dict, expires_delta: Optional[timedelta] = None):
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=15)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, secretkey, algorithm=algorithm)
    return encoded_jwt
