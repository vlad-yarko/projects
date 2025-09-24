from flask_restx import Namespace, fields, reqparse


ns = Namespace('txt', description='Txt handling')

# header = reqparse.RequestParser()
# header.add_argument(
#     'X-CSRF-Token',
#     location='headers',
#     type=str,
#     required=False,
#     help='CSRF token is required'
# )

file = reqparse.RequestParser()
file.add_argument(
    'file',
    location='files',
    type='FileStorage',
    required=True,
    help='File is required'
)

model200 = ns.model(
    "Good request",
    {
        'content': fields.String(description='Content of txt file', example='Hello world')
    }
)

model422 = ns.model(
    'Incorrect file',
    {
        'message': fields.String(description='Error message', example='Incorrect file')
    }
)
