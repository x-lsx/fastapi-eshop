from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from sqlalchemy.orm import selectinload
from typing import List, Optional

from ..models.user import User
from ..schemas.auth_user import UserCreate

class UserRepository:
    
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_all(self) -> List[User]:
        """Возвращает всех пользователей"""
        result = await self.db.execute(select(User))
        return result.scalars().all()

    async def get_by_id(self, user_id: int) -> Optional[User]:
        """Возвращает Пользователя по ID"""
        result = await self.db.execute(select(User).where(User.id == user_id)) 
        return result.scalar_one_or_none()
    
    async def get_by_username(self, username: str) -> Optional[User]:
        """Возвращает Пользователя по USERNAME"""
        result = await self.db.execute(select(User).where(User.username == username))
        return result.scalar_one_or_none()
    
    async def get_by_email(self, email: str) -> Optional[User]:
        """Возвращает Пользователя по EMAIL"""
        result = await self.db.execute(select(User).where(User.email == email))
        return result.scalar_one_or_none()
    
    async def update(self, user_id: int, user_data: dict) -> Optional[User]:
        """Обновляет поля Пользователя"""
        user = await self.get_by_id(user_id)
        if not user:
            return None
        
        for field, value in user_data.items():
            if hasattr(User, field):
                setattr(user, field, value)
        await self.db.commit()
        await self.db.refresh(user)
        return user    
    
    async def create(self, user_data: UserCreate) -> User:
        """Создает Пользователя"""
        user = User(**user_data.model_dump())
        self.db.add(user)
        await self.db.commit()
        await self.db.refresh(user)
        return user