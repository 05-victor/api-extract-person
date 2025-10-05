import os
from tkinter import E
from ultralytics import YOLO
import yaml, requests

with open("config.yaml", 'r') as f:
    config = yaml.safe_load(f)

def download_model():
    os.makedirs("model", exist_ok=True)
    path = os.path.join("model", config['name'])

    if not os.path.exists(path):
        try:

            r = requests.get(config['url'])
            with open(path, 'wb') as model_file:
                model_file.write(r.content)
        except Exception as e:
            return Exception("Error downloading model: " + str(e))
