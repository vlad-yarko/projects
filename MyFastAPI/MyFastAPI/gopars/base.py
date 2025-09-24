from abc import ABC, abstractmethod
from aiohttp import ClientSession


class Url(ABC):
    def __init__(self, url, params: dict | None = None):
        if params is None:
            params = {}
        self.url = url
        self.params = params

    async def get(self, type):
        try:
            async with ClientSession() as session:
                async with session.get(
                        url=self.url,
                        params=self.params
                ) as response:
                    if type.lower() == 'json':
                        self.json = await response.json()
                    else:
                        self.html = await response.text()
                    return self
        except Exception as e:
            raise ValueError(str(e))

    @abstractmethod
    def parse_data(self):
        pass
