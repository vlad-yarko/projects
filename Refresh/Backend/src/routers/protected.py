from flask import jsonify, Blueprint, request, make_response
from jwt import ExpiredSignatureError, DecodeError

import asyncio

from ..utils.jwt import decode_token
from ..databases.redis_client import redis_client

router = Blueprint('protected', __name__)


@router.route('/username')
async def username_hand():
    """
        Refresh access token
        ---
        tags:
            - Protected
        consumes:
            - application/json
        parameters:
            - name: Authorization
              in: header
              type: string
              required: true
              description: Bearer token - Bearer {token}
        responses:
            200:
                description: Access token is valid
                schema:
                    type: object
                    properties:
                        message:
                            type: string
                            description: API message
                            example: Access token is valid
                        username:
                            type: string
                            description: Username of user
                            example: Vladik
            401:
                description: Access token is not valid
                schema:
                    type: object
                    properties:
                        message:
                            type: string
                            description: Error API message
                            example: Access token is not valid
    """
    bearer = request.headers.get('Authorization')
    if not bearer:
        response = make_response(jsonify(
            message='Access token is missing'
        ), 401)
        return response
    try:
        bearer = bearer.split()[1]
        payload = decode_token(bearer)
        username = payload.get('sub')
        if not username:
            raise ValueError('')
    except (ExpiredSignatureError, DecodeError, ValueError, IndexError):
        response = make_response(jsonify(
            message='Access token is invalid'
        ), 401)
        return response
    response = make_response(jsonify(
        message='Access token is valid',
        username=username
    ), 200)
    return response


@router.route('/cached')
async def cached_hand():
    """
        Refresh access token
        ---
        tags:
            - Protected
        consumes:
            - application/json
        parameters:
            - name: Authorization
              in: header
              type: string
              required: true
              description: Bearer token - Bearer {token}
        responses:
            200:
                description: Access token is valid
                schema:
                    type: object
                    properties:
                        message:
                            type: string
                            description: API message
                            example: Access token is valid
                        source:
                            type: string
                            description: source of comming data
                            example: Cache
            401:
                description: Access token is not valid
                schema:
                    type: object
                    properties:
                        message:
                            type: string
                            description: Error API message
                            example: Access token is not valid
    """
    bearer = request.headers.get('Authorization')
    if not bearer:
        response = make_response(jsonify(
            message='Access token is missing'
        ), 401)
        return response
    try:
        bearer = bearer.split()[1]
        payload = decode_token(bearer)
        username = payload.get('sub')
        if not username:
            raise ValueError('')
    except (ExpiredSignatureError, DecodeError, ValueError, IndexError):
        response = make_response(jsonify(
            message='Access token is invalid'
        ), 401)
        return response
    cached_data = await redis_client.get(username)
    print('User', username)
    print('Cache', cached_data)
    if cached_data:
        response = make_response(jsonify(
            message=cached_data,
            source='Cache'
        ), 200)
        return response
    await asyncio.sleep(5)
    data = 'Access token is valid'
    response = make_response(jsonify(
        message=data,
        source='API'
    ), 200)
    await redis_client.setex(username, 60, data)
    return response
