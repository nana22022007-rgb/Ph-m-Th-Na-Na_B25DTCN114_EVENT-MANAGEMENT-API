from app.db.database import SessionLocal
from app.models.user import User
from app.core.security import get_password_hash

def create_admin():
    db = SessionLocal()
    admin_email = "admin@gmail.com"
    
    # Kiểm tra xem admin đã tồn tại chưa
    existing_admin = db.query(User).filter(User.email == admin_email).first()
    if existing_admin:
        print(f"Tài khoản Admin ({admin_email}) đã tồn tại!")
        db.close()
        return

    # Tạo tài khoản Admin mới
    admin_user = User(
        email=admin_email,
        full_name="System Admin",
        password_hash=get_password_hash("admin123"),
        role="ADMIN",
        is_active=True
    )
    
    db.add(admin_user)
    db.commit()
    print(f"Đã tạo thành công tài khoản ADMIN: {admin_email} / admin123")
    db.close()

if __name__ == "__main__":
    create_admin()