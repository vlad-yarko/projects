from requests import get
import hmac
import hashlib
import time


API_KEY = 'hMiElA6PsBgQOpssyf'
API_SECRET = 'yHFrAGpV4Z8zoFRA4sQy3yyOTs58S0q1U0oD'
BASE_URL = 'https://api-testnet.bybit.com'


def signature(params):
    params = '&'.join([f"{key}={params[key]}" for key in sorted(params.keys())])
    return hmac.new(
        API_SECRET.encode(),
        params.encode(),
        digestmod=hashlib.sha256
    ).hexdigest()


def get_balance():
    endpoint = '/v5/account/wallet-balance'
    params = {}
    params['api_key'] = API_KEY
    params["timestamp"] = str(int(time.time() * 1000))
    params['accountType'] = 'UNIFIED'
    params['coin'] = 'BTC'
    params['sign'] = signature(params)

    response = get(
        url=BASE_URL + endpoint,
        params=params
    )

    return response.json()


print(get_balance())
