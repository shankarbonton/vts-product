from datetime import timedelta
from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.ext.asyncio import AsyncSession

from app.api import deps
from app.core import security
from app.core.config import settings
from app.crud.crud_user import user
from app.schemas.schemas import User, UserCreate, UserUpdate, Token

router = APIRouter()

@router.post('/login', response_model=Token, summary="Login and get access token")
async def login(
    db: AsyncSession = Depends(deps.get_db),
    form_data: OAuth2PasswordRequestForm = Depends()
) -> Any:
    """
    Login with username + password to receive a JWT Bearer token.
    Use this token in the **Authorize** button (or as `Authorization: Bearer <token>`) to access protected endpoints.
    """
    db_user = await user.authenticate(db, username=form_data.username, password=form_data.password)
    if not db_user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
        )
    access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    return {
        "access_token": security.create_access_token(
            db_user.user_id, expires_delta=access_token_expires
        ),
        "token_type": "bearer",
    }

@router.get('/', response_model=List[User])
async def read_users(
    db: AsyncSession = Depends(deps.get_db),
    skip: int = 0,
    limit: int = 100,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Retrieve Users."""
    items = await user.get_multi(db, skip=skip, limit=limit)
    return items

@router.post('/', response_model=User)
async def create_user(
    *, db: AsyncSession = Depends(deps.get_db), item_in: UserCreate
) -> Any:
    """Create new User (no token required — use this to register)."""
    item = await user.create(db, obj_in=item_in)
    return item

@router.put('/{id}', response_model=User)
async def update_user(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    item_in: UserUpdate,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Update an existing User."""
    item = await user.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='User not found')
    item = await user.update(db=db, db_obj=item, obj_in=item_in)
    return item

@router.get('/{id}', response_model=User)
async def read_user(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Get User by ID."""
    item = await user.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='User not found')
    return item

@router.delete('/{id}', response_model=User)
async def delete_user(
    *, db: AsyncSession = Depends(deps.get_db),
    id: int,
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    """Delete a User."""
    item = await user.get(db=db, id=id)
    if not item:
        raise HTTPException(status_code=404, detail='User not found')
    item = await user.remove(db=db, id=id)
    return item
