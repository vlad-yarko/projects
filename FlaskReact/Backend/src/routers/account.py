from flask import Blueprint, request, jsonify, g

from random import randint

from src.schemas.signup import SighUpSchema
from src.mail.mail import custom_email
from src.mail.mail_schemas import mail_schema
from src.databases.red import create_redis_client
from src.databases.models import User


router = Blueprint('account', __name__)


@router.before_request
async def before_request_hand():
    if 'redis' not in g:
        g.redis = await create_redis_client()
        g.redis.incr('id')


@router.route('/signup', method=['POST'])
async def handle_form_signup_hand():
    if request.method == 'POST':
        data = request.get_json()
        try:
            u = SighUpSchema(**data)
            await u.model_async_validate()
        except Exception as e:
            return jsonify({'message': 'error', 'error': e}), 409
        email = data.get('email')
        code = randint(100000, 999999)
        session_id = await g.redis.incr('id')
        await g.redis.set(f'user:{session_id}', {
            'username': data.get('username'),
            'password': data.get('password').encode(),
            'email': email,
            'code': code
        }, )
        await g.redis.expire(f'user{session_id}', 180)
        await custom_email(
            recipients=[email],
            subject='Authorization',
            body=mail_schema(email=email, code=code)
        )
        return jsonify({'message': 'ok'})


@router.route('/verify_mail', method=['POST'])
async def send_mail_hand():
    if request.method == 'POST':
        headers = request.headers
        data = request.get_json()
        user_code = data.get('code')
        session_id = headers.get('Session-id')
        user_data = await g.redis.get(f'user:{session_id}')
        code = user_code.get('code')
        if code == user_code:
            username = user_data.get('username')
            password = user_data.get('password')
            email = user_data.get('email')
            await User.create_user(username, password, email)
            return jsonify({'message': 'ok'})
        return jsonify({'message': 'ok'})


@router.route('/login', method=['POST'])
async def handle_form_login_hand():
    if request.method == 'POST':
        data = request.get_json()
        try:
            pass
        except Exception as e:
            jsonify({'message': 'error', 'error': e}), 409
        return jsonify({'meesage': 'ok', 'token': ''})


@router.teardown_request
async def teardown_request_hand():
    redis = g.pop('redis', None)
    if redis is not None:
        await redis.close()
