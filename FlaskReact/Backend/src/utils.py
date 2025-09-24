from jwt import encode, decode
from jwt.exceptions import ExpiredSignatureError


ALGORITHM = ['RS256']
with open('keys/public_key.pem') as file:
    PUBLIC_KEY = file.read()
with open('keys/private_key.pem') as file:
    PRIVATE_KEY = file.read()


def decode_token(token: str) -> str:
    try:
        decoded_token = decode(
            jwt=token,
            key=PUBLIC_KEY,
            algorithms=ALGORITHM
        )
        return 'ok'
    except ExpiredSignatureError:
        return ''


def encode_token(payload: dict) -> None:
    token = encode(
        payload=payload,
        key=PRIVATE_KEY,
        algorithm=ALGORITHM
    )
