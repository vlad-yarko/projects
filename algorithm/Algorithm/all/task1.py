from flask import Flask, jsonify

import logging
import unittest


app = Flask(__name__)

logging.basicConfig(
    filename='logs.log',
    filemode='w',
    level=logging.INFO,
    format='%(name)s:%(levelname)s - %(message)s'
)
api_logger = logging.getLogger('API')
unittest_logger = logging.getLogger('UNITTEST')


@app.route('/error', methods=['GET'])
def error():
    api_logger.error('Something went wrong')
    api_logger.error('Status - 500')
    return jsonify({"error": "Something went wrong"}), 500


class TestAPI(unittest.TestCase):
    def setUp(self):
        self.app = app.test_client()
        self.app.testing = True

    def test_error(self):
        unittest_logger.info('Testing started')
        response = self.app.get('/error')
        self.assertEqual(response.status_code, 500)
        self.assertEqual(response.json, {"error": "Something went wrong"})


if __name__ == '__main__':
    unittest.main()
