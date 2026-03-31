import asyncio
from app.db.session import engine
from app.db.base_class import Base

# Import models so they are registered with Base.metadata
from app.models.models import *

from sqlalchemy import text

async def init_db():
    print("Enabling PostGIS extension...")
    async with engine.begin() as conn:
        try:
            await conn.execute(text("CREATE EXTENSION IF NOT EXISTS postgis;"))
            print("PostGIS enabled.")
        except Exception as e:
            print(f"Warning: Could not enable POSTGIS automatically: {e}")
            
    print("Creating database tables...")
    async with engine.begin() as conn:
        # Create all tables
        await conn.run_sync(Base.metadata.create_all)
    print("Tables created successfully!")

if __name__ == "__main__":
    asyncio.run(init_db())
