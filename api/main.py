import os
from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/')
def hello():
    return "Hello world"

if __name__ == "__main__":
    print('test')
