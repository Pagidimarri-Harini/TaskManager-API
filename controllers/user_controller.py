from fastapi import APIRouter, Depends, HTTPException, Request, Header, BackgroundTasks
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from schemas import UserResponse, UserCreate, LoginSchema
from database import get_db
from sqlalchemy.orm import Session
from models import UserModel
from pwdlib import PasswordHash
import jwt
from settings import settings
from datetime import datetime, timedelta, timezone
from helpers import is_auth
from mail import send_email


user_router = APIRouter()

password_hash = PasswordHash.recommended()
EXP_TIME = 30
security = HTTPBearer()

def get_password_hash(pswd):
     return password_hash.hash(pswd)

def verify_password(plain_password, hashed_password):
     return password_hash.verify(plain_password, hashed_password)

@user_router.post("/register", response_model = UserResponse, status_code=201)
async def register(user:UserCreate, bg_task: BackgroundTasks, db: Session = Depends(get_db)):
    is_user = db.query(UserModel).filter(UserModel.username == user.username).first()
    if is_user:
        raise HTTPException(status_code=400, detail="Username already exists")
    is_email = db.query(UserModel).filter(UserModel.email == user.email).first()
    if is_email:
        raise HTTPException(status_code=400, detail="Email already exists") # Bad Request
    
    hash_password = get_password_hash(user.password)

    new_user = UserModel(username = user.username, 
                         email = user.email,
                         hashed_password = hash_password)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)


    bg_task.add_task(send_email, [new_user.email])

    return new_user

@user_router.post("/login", status_code=200)
def login(user: LoginSchema, db: Session = Depends(get_db)):
    is_user = db.query(UserModel).filter(UserModel.username == user.username).first()
    if not is_user:
        raise HTTPException(status_code=401, detail = "Wrong username") # Unauthorized
    if not verify_password(user.password, is_user.hashed_password):
        raise HTTPException(status_code=401, detail = "Wrong password")

    exp_time = datetime.now(timezone.utc) + timedelta(minutes=30)
    token = jwt.encode({"_id": is_user.id, "exp": exp_time.timestamp()}, settings.SECRET_KEY, settings.ALGORITHM)

    return {"token": token}




     
     

     
    
     
     
     
     



