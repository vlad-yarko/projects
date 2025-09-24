from fastapi import APIRouter


from src.http_client import HTTPClientCoin

router = APIRouter(
    prefix='/currencies'
)

coin_client = HTTPClientCoin()


@router.get('/')
async def currencies_hand():
    return await coin_client.get_all_coins()


@router.get('/{id}')
async def currency_hand(id: int):
    return await coin_client.get_coin(id)
