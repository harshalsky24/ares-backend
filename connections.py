#mongo
from pymongo import MongoClient
from os import environ

MONGO_HOST = environ.get('MONGO_HOST','localhost')

client = MongoClient('localhost', 27017)

db = client['ares']

coll = db['name']