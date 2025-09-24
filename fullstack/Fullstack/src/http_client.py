from aiohttp import ClientSession
from async_lru import alru_cache

from src.config import settings


class HTTPClient:
    def __init__(self, base_url, headers):
        self.session = ClientSession(
            base_url=base_url,
            headers=headers
        )


class HTTPClientCoin(HTTPClient):
    def __init__(self):
        super().__init__(
            'https://pro-api.coinmarketcap.com',
            {
                'X-CMC_PRO_API_KEY': settings.API_KEY
            }
        )

    @alru_cache
    async def get_all_coins(self):
        async with self.session.get('/v1/cryptocurrency/listings/latest') as response:
            resp = await response.json()
            return resp['data']

    @alru_cache
    async def get_coin(self, id):
        async with self.session.get(
                '/v2/cryptocurrency/quotes/latest',
                params={'id': id}
                                    ) as response:
            resp = await response.json()
            return resp['data'][str(id)]
