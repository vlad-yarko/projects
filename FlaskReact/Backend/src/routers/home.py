from flask import Blueprint, jsonify, request, abort

from src.utils import decode_token


router = Blueprint('home', __name__)


@router.route('/')
async def home_hand():
    """
    Home page
    ---
    tags:
        - Base
    consumes:
        - application/json
    parameters:
        - in: header
          name: Bearer
          type: string
          required: false
          description: Access token
    responses:
        200:
            description: Message to front
            schema:
                type: object
                properties:
                    message:
                        type: string
                        description: Front message
                        example: "Hello world"
        401:
            description: Loh
    """

    token = request.headers.get('Bearer')
    is_token = decode_token(token)
    if is_token:
        return jsonify({'message': 'ok'})
    abort(401)
