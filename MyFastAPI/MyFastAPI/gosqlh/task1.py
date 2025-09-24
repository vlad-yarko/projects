from base import Database
from asyncpg import connect
from asyncio import run

# Цікаво було зробити з asyncpg, тому мучайся), потрібно буде зробити базу даних в терміналі, а далі можеш розкоментувати строки в main де потрібно створити таблицю і тд



class Task1(Database):

    async def select(self):
        conn = await connect(
                user=self.user,
                host=self.host,
                password=self.password,
                port=self.port,
                database=self.database)
        data = await conn.fetch("""
SELECT * FROM users
WHERE age >= 25
AND favorite = 1
""")
        await conn.close()
        return data


async def main():
    database = Task1(
        user='postgres',
        host='localhost',
        port=5432,
        database='contacts',
        password='1234'
    )
#     await database.common_query("""
# CREATE TABLE users (
# 	id serial PRIMARY KEY NOT NULL,
# 	age integer NOT NULL,
# 	favorite integer NOT NULL
# );
#
# CREATE INDEX max_speed ON users (age, favorite);
# """)
#     await database.common_query("""
# INSERT INTO users (age, favorite) VALUES
# (-1, 0),
# (-2, 1),
# (127, 0),
# (1488, 1);
# """)
    return await database.select()


data = run(main())
print(data)
