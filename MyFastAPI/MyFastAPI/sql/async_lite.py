from aiosqlite import connect
import asyncio


async def select_all():
    async with connect('hell_yeah.db') as conn:
        async with conn.execute("SELECT * FROM genders") as cursor:
            return await cursor.fetchall()


async def insert_data():
    async with connect('hell_yeah.db') as conn:
        await conn.execute("""
INSERT INTO genders (name) VALUES
('vlad'),
('yebobo');
""")
        await conn.commit()


async def main():
    await insert_data()
    return await select_all()


print(asyncio.run(main()))

