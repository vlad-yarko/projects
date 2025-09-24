from flask import request, jsonify, make_response
from flask_restx import Resource
from asgiref.sync import async_to_sync

from app.src.swagger.txt_swagger import *


@ns.route('/send')
class TxtHandle(Resource):
    @ns.doc(
        description='Sending txt file',
        tags=['TXT'],
        responses={
            200: ('Content', model200),
            422: ('Bad file', model422)
        }   
    )
    @async_to_sync()
    @ns.expect(file)
    async def post(self):
        f = request.files.get('file')
        if f:
            if f.filename.split('.')[-1] == 'txt':
                content = f.read()
                response = make_response(jsonify(content=content.decode('utf-8')), 200)
                return response
            response = make_response(jsonify(message='Incorrect extension'), 422)
            return response
        response = make_response(jsonify(message='Incorrect file'), 422)
        return response
