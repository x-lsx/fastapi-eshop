from fastapi import APIRouter, Depends, status, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from ..db import get_db
from ..schemas.auth_user import UserCreate, UserLogin, UserResponse, Token, UserUpdate
from ..services.user_service import UserService
from ..utils.user_jwt import get_current_user
from ..models.user import User

router = APIRouter(prefix="/users", tags=["Users"])

@router.post("/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def register_user(user_data: UserCreate, db: AsyncSession = Depends(get_db)):
    service = UserService(db)
    try:
        return await service.register_user(user_data)
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))

@router.post("/login", response_model = Token, status_code = status.HTTP_200_OK)
async def login_user(user_data: UserLogin, db: AsyncSession = Depends(get_db)):
    service = UserService(db)
    return await service.login_user(user_data)

@router.get("/me", response_model=UserResponse)
async def get_current_user_info(current_user: User = Depends(get_current_user)):
    return current_user

@router.put("/me", response_model=UserResponse)
async def update_user_info(user_data: UserUpdate, current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)):
    
    service = UserService(db)
    return await service.update_user(current_user.id, user_data)

