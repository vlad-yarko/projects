from flask import Blueprint, jsonify
from flask_wtf.csrf import generate_csrf


router = Blueprint('csrf', __name__)


@router.route('/')
async def txt_handle():
    """
    CSRF tokens
    ---
    tags:
        - CSRF
    consumes:
        - application/json
    responses:
    200:
        description: CSRF token
        schema:
            csrf_token:
                type: string
                description: CSRF token
                example: dfsa;klfdskl;fdsalk;fdsa;lhkfdsa;lkh
    """
    csrf_token = generate_csrf()
    response = jsonify(csrf_token=csrf_token)
    return response
