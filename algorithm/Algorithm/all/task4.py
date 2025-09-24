from flask import Flask, request, jsonify

import unittest
import json

app = Flask(__name__)


@app.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    if data.get("username") == "admin" and data.get("password") == "secret":
        return jsonify({"message": "Login successful"}), 200
    return jsonify({"message": "Invalid credentials"}), 401


class TestAPI(unittest.TestCase):
    def setUp(self):
        self.app = app.test_client()
        self.app.testing = True

    def test_login(self):
        data = {
            'username': 'mister business',
            'password': '1234'
            # 'username': 'admin',
            # 'password': 'secret'
        }
        response = self.app.post('/login', data=json.dumps(data), content_type='application/json')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json, {"message": "Login successful"})


if __name__ == '__main__':
    unittest.main()
