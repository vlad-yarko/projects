import os

from dotenv import load_dotenv, find_dotenv


load_dotenv(find_dotenv())


TOKEN = os.getenv('TOKEN')
DATABASE = os.getenv('DB')
API_HASH = os.getenv('API_HASH')
API_ID = os.getenv('API_ID')
