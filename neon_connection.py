import asyncio
import os
from sqlalchemy.ext.asyncio import create_async_engine
from sqlalchemy import text
from dotenv import load_dotenv

load_dotenv()
DATABASE_URL = os.getenv("NEON_DB_URL")

engine = create_async_engine(DATABASE_URL, echo=False, future=True)

async def test_fetch_data():
    async with engine.connect() as conn:
        # Example 1: Fetch first 5 brands
        brands = await conn.execute(text("SELECT * FROM brand_profile LIMIT 5;"))
        print("\n🧩 Brand Profile:")
        for row in brands:
            print(dict(row._mapping))  # ✅ FIXED

        # Example 2: Fetch some sales data
        sales = await conn.execute(text("SELECT * FROM sales LIMIT 5;"))
        print("\n💰 Sales Data:")
        for row in sales:
            print(dict(row._mapping))  # ✅ FIXED

        await conn.close()

if __name__ == "__main__":
    asyncio.run(test_fetch_data())
