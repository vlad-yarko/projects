from flask import Flask, jsonify

import unittest


app = Flask(__name__)


@app.route('/')
def home_hand():
    return jsonify(message='Hello')


class TestAPI(unittest.TestCase):
    def setUp(self):
        self.app = app.test_client()
        self.app.testing = True

    def test_home_hand(self):
        response = self.app.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json, {'message': 'Hello'})


if __name__ == '__main__':
    unittest.main()
