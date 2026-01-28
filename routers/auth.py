# from fastapi import APIRouter, Depends, HTTPException
# from sqlalchemy.orm import Session
# from database import SessionLocal
# from models import User
# from schemas import UserRegister, UserLogin
# from dependencies import hash_password, verify_password, create_token

# router = APIRouter(prefix="/auth", tags=["Auth"])

# def get_db():
#     db = SessionLocal()
#     try:
#         yield db
#     finally:
#         db.close()

# @router.post("/register")
# def register(user: UserRegister, db: Session = Depends(get_db)):
#     if db.query(User).filter(User.email == user.email).first():
#         raise HTTPException(400, "User already exists")

#     new_user = User(
#         name=user.name,
#         email=user.email,
#         password=hash_password(user.password)
#     )
#     db.add(new_user)
#     db.commit()
#     return {"message": "Registered successfully"}

# @router.post("/login")
# def login(data: UserLogin, db: Session = Depends(get_db)):
#     user = db.query(User).filter(User.email == data.email).first()

#     if not user or not verify_password(data.password, user.password):
#         raise HTTPException(400, "Invalid credentials")

#     token = create_token({"id": user.id})
#     return {
#         "token": token,
#         "user": {"id": user.id, "name": user.name, "email": user.email}
#     }
