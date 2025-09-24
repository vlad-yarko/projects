from base import Database
from asyncpg import connect
from asyncio import run


# Цікаво було зробити з asyncpg, тому мучайся), потрібно буде зробити базу даних в терміналі, а далі можеш розкоментувати строки в main де потрібно створити таблицю і тд


class Task2(Database):
    async def select(self):
        conn = await connect(
            user=self.user,
            host=self.host,
            password=self.password,
            port=self.port,
            database=self.database)
        data = await conn.fetch("""
SELECT * FROM customers
WHERE city = 'Seattle'
""")
        await conn.close()
        return data


async def main():
    database = Task2(
        user='postgres',
        host='localhost',
        port=5432,
        database='contacts',
        password='1234'
    )
#     await database.common_query("""
# CREATE TABLE customers (
#     id serial PRIMARY KEY NOT NULL,
#     city TEXT NOT NULL
#     -- Я вирішив шо доста, нафіг треба ті дані та індекси)
# )
# """)
#     await database.common_query("""
# INSERT INTO customers (city) VALUES
# ('Seattle'),
# ('Seattle'),
# ('Seattle'),
# ('Seattle'),
# ('LOH'),
# ('LOH'),
# ('LOH'),
# ('LOH');
# """)
    return await database.select()


data = run(main())
print(data)
