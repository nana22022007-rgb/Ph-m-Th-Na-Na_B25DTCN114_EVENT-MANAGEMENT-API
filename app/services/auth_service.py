from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.core.security import (
    create_access_token,
    get_password_hash,
    verify_password,
)
from app.models.user import User
from app.schemas.auth import LoginRequest
from app.schemas.user import UserCreate


def register_user(db: Session, user_in: UserCreate) -> User:
    # 1. Kiểm tra email tồn tại
    existing_user = db.query(User).filter(User.email == user_in.email).first()
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email này đã được đăng ký trên hệ thống.",
        )

    # 2. Hash mật khẩu và lưu DB
    hashed_pass = get_password_hash(user_in.password)
    new_user = User(
        email=user_in.email,
        password_hash=hashed_pass,
        full_name=user_in.full_name,
        role="USER",
        is_active=True,
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user


def authenticate_user(db: Session, login_in: LoginRequest) -> dict:
    # 1. Tìm user theo email
    user = db.query(User).filter(User.email == login_in.email).first()

    # 2. Kiểm tra mật khẩu
    if not user or not verify_password(login_in.password, user.password_hash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Email hoặc mật khẩu không chính xác",
        )

    # 3. Kiểm tra tài khoản bị khóa
    if not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Tài khoản đã bị khóa",
        )

    # 4. Tạo JWT token
    user_role = str(user.role) if user.role else "USER"
    access_token = create_access_token(user_id=user.id, role=user_role)

    return {"access_token": access_token, "token_type": "bearer"}