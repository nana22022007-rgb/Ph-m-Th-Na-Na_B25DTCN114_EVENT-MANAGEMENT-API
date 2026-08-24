from datetime import datetime, timedelta
from passlib.context import CryptContext
from jose import ExpiredSignatureError, JWTError, jwt

from app.core.config import settings

# Cấu hình thuật toán mã hóa Bcrypt
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


# Mã hóa mật khẩu
def get_password_hash(password: str) -> str:
    return pwd_context.hash(password)


# Kiểm tra mật khẩu người dùng nhập có đúng k
def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)


# 3. Tạo JWT Token khi Đăng nhập thành công
def create_access_token(user_id: int, role: str) -> str:
    expire = datetime.utcnow() + timedelta(
        minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES
    )

    payload = {
        "sub": str(user_id),  
        "role": role,        
        "exp": expire,       
    }

    return jwt.encode(payload, settings.SECRET_KEY, algorithm=settings.ALGORITHM)


# 4. Giải mã JWT Token để lấy thông tin bên trong
def decode_access_token(token: str) -> dict | None:
    try:
        payload = jwt.decode(
            token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM]
        )
        return payload
    except ExpiredSignatureError:
        # Token đã hết hạn
        return {"error": "token_expired"}
    except JWTError:
        # Token sai, bị sửa đổi hoặc không đúng định dạng
        return {"error": "token_invalid"}