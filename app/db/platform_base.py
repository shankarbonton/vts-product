"""
Platform-level SQLAlchemy Base — used only for central vts_platform tables.
Separate from tenant Base to avoid table conflicts.
"""
from sqlalchemy.orm import DeclarativeBase


class PlatformBase(DeclarativeBase):
    pass
