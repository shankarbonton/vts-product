"""
Creates the vts_platform PostgreSQL database if it doesn't exist, then creates all platform tables.
Run this ONCE during initial server setup.
"""
import asyncio
import asyncpg
from app.db.platform_session import platform_engine
from app.db.platform_base import PlatformBase
from app.platform import models  # noqa: F401


async def create_platform_database():
    """Create vts_platform database using the postgres system DB."""
    try:
        conn = await asyncpg.connect(
            host="localhost",
            port=5432,
            user="postgres",
            password="root",
            database="postgres",  # connect to system db first
        )
        exists = await conn.fetchval(
            "SELECT 1 FROM pg_database WHERE datname = 'vts_platform'"
        )
        if not exists:
            await conn.execute("CREATE DATABASE vts_platform")
            print("[OK] Database 'vts_platform' created.")
        else:
            print("[INFO] Database 'vts_platform' already exists.")
        await conn.close()
    except Exception as e:
        print("[ERROR] Failed to create database: " + str(e))
        raise


async def init_platform_db():
    print("\nCreating platform database tables in vts_platform...")
    async with platform_engine.begin() as conn:
        await conn.run_sync(PlatformBase.metadata.create_all)
    print("[OK] Platform tables created: tenants, tenant_db_map, subscriptions")


async def main():
    await create_platform_database()
    await init_platform_db()
    print("\n[DONE] Platform database setup complete!")


if __name__ == "__main__":
    asyncio.run(main())
