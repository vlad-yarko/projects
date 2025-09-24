from flask import Flask, jsonify
import unittest

app = Flask(__name__)


@app.route('/status', methods=['GET'])
def status():
    return jsonify({"status": "running"}), 200


class FlaskTest(unittest.TestCase):
    def setUp(self):
        self.app = app.test_client()
        self.app.testing = True

    def test_status(self):
        response = self.app.get('/status')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json['status'], 'running')


if __name__ == '__main__':
    unittest.main()
