import cv2
from download_model import config
from ultralytics import YOLO
import os
import base64
import numpy as np


def service_extract(files):
    # check file in files
    if 'file' not in files:
        return {"error": "File is required"}, 400 # Bad request
    
    path = os.path.dirname(os.path.abspath(__file__))
    path_model = os.path.join(path,"..","model", config['name'])

    file = files['file']
    model = YOLO(path_model)
    
    path_upload = os.path.join(path,"..","uploads")

    os.makedirs(path_upload, exist_ok = True)
    file_path = os.path.join(path_upload, file.filename)
    file.save(file_path)


    path_result = os.path.join(path,"..","results")
    os.makedirs(path_result, exist_ok = True)

    result = model(file_path, conf = 0.5)[0]
    
    #image_plot = result.plot() # plot all boxes 


    #path_save = os.path.join(path_result, "result_" + file.filename)
    #cv2.imwrite(path_save, image_plot)

    os.remove(file_path)
    #os.remove(path_save)
    
    
    masks = result.masks
    person_map = None
    if masks is not None:
        classes = result.boxes.cls.cpu().numpy().astype(int)
        
        person_indices = np.where(classes == 0)[0] # person

        if len(person_indices) > 0:
            #tensor -> numpy
            h,w = masks.data.shape[1:]
            person_map = np.zeros((h,w), dtype = np.uint8)

            for i, idx in enumerate(person_indices):
                mask = masks.data[idx].cpu().numpy()
                mask_binary = (mask > 0.5).astype(np.uint8)
                person_map[mask_binary == 1] = i + 1
    
    if person_map is None:
        return {"message": "ok", "mask" : None}, 200

    _, buffer= cv2.imencode('.png', person_map)
    base64_mask = base64.b64encode(buffer).decode('utf-8')

    return {"message": "ok", "mask": base64_mask}, 200
