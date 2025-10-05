from controller.controller import api
from download_model import download_model, config
from flask import Flask, request, jsonify
from flask_cors import CORS
import os

app = Flask(__name__)
CORS(app)
app.register_blueprint(api)

if __name__ == "__main__":
    download_model()

    app.run(debug = True, port = 5000, host = "0.0.0.0")


