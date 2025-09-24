from abc import abstractmethod, ABC
from asyncpg import connect

# Цікаво було зробити з asyncpg, тому мучайся), потрібно буде зробити базу даних в терміналі, а далі можеш розкоментувати строки в main де потрібно створити таблицю і тд


class Database(ABC):

    def __init__(
            self,
            user,
            host,
            password,
            port,
            database
    ):
        self.user = user
        self.host = host,
        self.password = password
        self.port = port
        self.database = database

    async def common_query(self, sql):
        try:
            conn = await connect(
                user=self.user,
                host=self.host,
                password=self.password,
                port=self.port,
                database=self.database)
            await conn.execute(sql)
            await conn.close()
            return "Success"
        except Exception as e:
            print(f"You are loh - {e}")

    @abstractmethod
    async def select(self):
        pass
