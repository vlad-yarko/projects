from flask import jsonify, request, make_response, Blueprint
from flask_cors import cross_origin
from jwt import ExpiredSignatureError
from redis.asyncio import Redis

import re

from ..schemas.auth_schema import SignUpSchema, LogInSchema
from ..utils.utils import hash_password
from ..databases.models import User
from ..utils.jwt import create_refresh_token, create_access_token, decode_token


router = Blueprint('auth', __name__)

# @cross_origin(supports_credentials=True)


@router.route('/signup', methods=['POST'])
async def signup_hand():
    """
        Register account
    ---
    tags:
        - AUTH
    consumes:
        - multipart/form-data
    parameters:
      - name: username
        in: formData
        type: string
        required: true
        description: Username to register
      - name: password
        in: formData
        type: string
        required: true
        description: Password to register
    responses:
        200:
            description: Correct credentials
            schema:
                type: object
                properties:
                    message:
                        type: string
                        description: API message
                        example: Good credentials
        422:
            description: Invalid credentials
            schema:
                type: object
                properties:
                    message:
                        type: string
                        description: error message
                        example: Password is invalid
    """
    form = request.form
    username = form.get('username')
    password = form.get('password')
    data = {
        'username': username,
        'password': password
    }
    try:
        user = SignUpSchema(**data)
        await user.model_async_validate()
        password = hash_password(password)
        await User.register_user(username, password)
        response = make_response(jsonify(
            message='Good'
        ), 200)
        return response
    except ValueError as e:
        error_message = re.search(r'Username is already taken', str(e)).group(0)
        response = make_response(jsonify(
            message=error_message
        ), 422)
        return response


@router.route('/login', methods=['POST'])
async def login_hand():
    """
        Authenticate
    ---
    tags:
        - AUTH
    consumes:
        - multipart/form-data
    parameters:
      - name: username
        in: formData
        type: string
        required: true
        description: Username to authenticate
      - name: password
        in: formData
        type: string
        required: true
        description: Password to authenticate
    responses:
        200:
            description: Correct credentials
            schema:
                type: object
                properties:
                    message:
                        type: string
                        description: API message
                        example: Good credentials, refresh token is created
        409:
            description: Refresh token is already exist
            schema:
                type: object
                properties:
                    message:
                        type: string
                        description: Error API message
                        example: Refresh token has already found
        422:
            description: Invalid credentials
            schema:
                type: object
                properties:
                    message:
                        type: string
                        description: error message
                        example: Password is invalid
    """
    rt = request.cookies.get('refresh_token')
    if rt:
        response = make_response(jsonify(
            message='Refresh token has already found'
        ), 409)
        return response
    form = request.form
    username = form.get('username')
    password = form.get('password')
    data = {
        'username': username,
        'password': password
    }
    try:
        user = LogInSchema(**data)
        await user.model_async_validate()
        refresh_token = create_refresh_token(username)
        response = make_response(jsonify(
            message='Good'
        ), 200)
        response.set_cookie(
            "refresh_token",
            refresh_token,
            httponly=True,
            secure=True,
            samesite='None',
            max_age=30 * 24 * 60 * 60
        )
        return response
    except ValueError as e:
        error_message = re.search(r'Incorrect password|Username has not found', str(e)).group(0)
        response = make_response(jsonify(
            message=error_message
        ), 422)
        return response


@router.route('/logout', methods=['POST'])
async def logout_hand():
    """
            Log out
        ---
        tags:
            - AUTH
        consumes:
            - application/json
        responses:
            200:
                description: Correct credentials
                schema:
                    type: object
                    properties:
                        message:
                            type: string
                            description: API message
                            example: Refresh token was deleted
            401:
                description: Refresh token is already expired or missing
                schema:
                    type: object
                    properties:
                        message:
                            type: string
                            description: API message
                            example: Refresh token was expired
        """
    refresh_token = request.cookies.get('refresh_token')
    if not refresh_token:
        # Refresh token is already expired or missing
        response = make_response(jsonify(
            message='You are not logged in'
        ), 401)
        return response
    response = make_response(jsonify(
        message='You logged out successfully'
    ), 200)
    response.delete_cookie(
        "refresh_token",
        httponly=True,
        secure=True,
        samesite='None',
    )
    return response


@router.route('/refresh', methods=['POST'])
async def refresh_hand():
    """
            Refresh access token
        ---
        tags:
            - AUTH
        consumes:
            - application/json
        responses:
            200:
                description: Refresh token is valid
                schema:
                    type: object
                    properties:
                        message:
                            type: string
                            description: API message
                            example: Refresh token is valid
                        bearerToken:
                            type: string
                            description: Bearer token
                            example: afdhaskljfhajklfjkafhjlajkf
            401:
                description: Refresh token missing
                schema:
                    type: object
                    properties:
                        message:
                            type: string
                            description: Error API message
                            example: Refresh token is missing
            403:
                description: Refresh token expired
                schema:
                    type: object
                    properties:
                        message:
                            type: string
                            description: Error API message
                            example: Refresh token is expired
    """
    cookies = request.cookies
    refresh_token = cookies.get('refresh_token')
    if not refresh_token:
        response = make_response(jsonify(
            message='Refresh token is missing'
        ), 401)
        return response
    try:
        refresh_payload = decode_token(refresh_token)
    except ExpiredSignatureError:
        response = make_response(jsonify(
            message='Refresh token is expired'
        ), 403)
        return response
    access_token = create_access_token(refresh_payload.get('sub'))
    response = make_response(jsonify(
        message='Refresh token is valid',
        bearerToken=access_token
    ))
    return response
