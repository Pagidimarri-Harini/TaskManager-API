from fastapi import HTTPException, Depends
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from models import UserModel
from settings import settings
from sqlalchemy.orm import Session
from database import get_db
import jwt

security = HTTPBearer()

def is_auth(credentials: HTTPAuthorizationCredentials = Depends(security), db: Session = Depends(get_db)):
    token = credentials.credentials
    try:
        data = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token has expired")
    except jwt.PyJWTError:
        raise HTTPException(status_code=401, detail="Invalid token")

    user_id = data.get("_id")
    user = db.query(UserModel).filter(UserModel.id == user_id).first()

    if not user:
         raise HTTPException(status_code=401, detail="User Unauthorized")
    return user