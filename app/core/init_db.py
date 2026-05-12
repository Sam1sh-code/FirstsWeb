from sqlalchemy import select, insert
from sqlalchemy.orm import Session 
from app.db.models import users 
from app.core.security import hash_password

def create_initial_admin(db: Session):
    
    query = select(users).where(users.c.username == "admin")     #формируем запрос на поиск пользователя 'admin'
    
    
    admin_user = db.execute(query).fetchone()       #выполняем запрос
    
    if not admin_user:
        # Проверка 
        hashed_pw = hash_password("Hashed_admin123")
        
        
        stmt = insert(users).values(                #формируем запрос на вставку
            username="admin",
            hashed_password=hashed_pw,
            role="admin"  
        )
        
        
        db.execute(stmt)                #Выполняем и сохраняем
        db.commit()
        print("Стартовый админ успешно создан!")
    else:
        print("Админ уже существует")