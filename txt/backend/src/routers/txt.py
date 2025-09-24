from flask import Blueprint, request, jsonify


router = Blueprint('txt', __name__)


@router.route('/send', methods=['POST'])
async def txt_handle():
    """
    TXT
    ---
    tags:
        - TXT
    consumes:
        - application/json
    responses:
    200:
        description: Content of file
        schema:
            content:
                type: string
                description: Content of file
                example: Hello world!
    422:
        description: Error message
        schema:
            message:
                type: string
                description: Error message
                example: Incorrect file
    """
    if request.method == 'POST':
        file = request.files['file']
        if file:
            if file.filename.split('.')[-1] == 'txt':
                content = file.read()
                return jsonify(content=content)
        return jsonify(message='Incorrect file'), 422
