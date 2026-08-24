from fastapi import Depends, HTTPException, status
from fastapi.security import APIKeyHeader
from sqlalchemy.orm import Session

from app.core.security import decode_access_token
from app.db.database import get_db
from app.models.user import User

api_key_header = APIKeyHeader(name="Authorization", auto_error=False)


def get_current_user(
    token: str = Depends(api_key_header), db: Session = Depends(get_db)
) -> User:
    if not token:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Thiếu Token xác thực",
        )

    if token.startswith("Bearer "):
        token = token.split(" ")[1]

    payload = decode_access_token(token)

    # 1. Bắt lỗi Token HẾT HẠN
    if payload == {"error": "token_expired"}:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token đã hết hạn, vui lòng đăng nhập lại",
        )

    # 2. Bắt lỗi Token SAI / BỊ SỬA ĐỔI
    if not payload or payload == {"error": "token_invalid"}:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token không hợp lệ",
        )

    user_id = payload.get("sub")
    if not user_id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token thiếu thông tin người dùng",
        )

    user = db.query(User).filter(User.id == int(user_id)).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Không tìm thấy người dùng",
        )

    return user


def require_admin(current_user: User = Depends(get_current_user)) -> User:
    """Gác cổng: Chỉ cho phép tài khoản có role ADMIN đi qua"""
    if current_user.role != "ADMIN":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Chỉ Admin mới có quyền truy cập",
        )
    return current_user