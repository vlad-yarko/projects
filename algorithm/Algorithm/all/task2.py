from flask import Flask, request, jsonify

import logging
import unittest
import json


app = Flask(__name__)

logging.basicConfig(
    filename='logs.log',
    filemode='w',
    level=logging.INFO,
    format='%(name)s:%(levelname)s - %(message)s'
)
api_logger = logging.getLogger('API')


@app.route('/user', methods=['POST'])
def user():
    data = request.get_json()
    if "username" not in data:
        api_logger.warning('Username is missing')
        return jsonify({"error": "Username is required"}), 400
    api_logger.info('Username exists')
    return jsonify({"message": f"Hello, {data['username']}!"}), 200


class TestAPI(unittest.TestCase):
    def setUp(self):
        self.app = app.test_client()
        self.app.testing = True

    def test_error(self):
        data = {
            'username': 'mister business'
        }
        response = self.app.post('/user', data=json.dumps(data), content_type='application/json')
        self.assertEqual(response.status_code, 200)
        username = data.get('username')
        if username:
            self.assertEqual(response.json, {"message": f"Hello, {data['username']}!"})


if __name__ == '__main__':
    unittest.main()
