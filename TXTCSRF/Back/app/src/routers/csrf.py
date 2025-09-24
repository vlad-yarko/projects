from flask import jsonify
from flask_restx import Resource
from flask_wtf.csrf import generate_csrf
from asgiref.sync import async_to_sync

from app.src.swagger.csrf_swagger import *


@ns.route('/get')
class CSRFHandle(Resource):
    @ns.doc(
        description='Giving CSRF token',
        tags=['CSRF'],
        responses={
            200: ('Content', model200)
        }
    )
    @ns.expect()
    @async_to_sync()
    async def get(self):
        csrf_token = generate_csrf()
        response = jsonify(csrfToken=csrf_token)
        response.set_cookie("csrf_token", csrf_token, samesite="Lax")
        return response
