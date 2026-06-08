from flask import Flask, request, jsonify
from detect import YOLOv5
from utils.general import cv2
import numpy as np
import base64

app = Flask(__name__)
yolov_5 = YOLOv5()

MAX_IMAGE_SIZE = 10 * 1024 * 1024  # 10 MB


@app.route("/", methods=["POST"])
def index():
    images = request.values.get("images")
    if not images:
        return jsonify({'error': 'missing "images" parameter'}), 400
    try:
        input_image = base64.b64decode(images)
    except Exception:
        return jsonify({'error': 'invalid base64 data'}), 400
    if len(input_image) > MAX_IMAGE_SIZE:
        return jsonify({'error': 'image too large'}), 413
    imBytes = np.frombuffer(input_image, np.uint8)
    iImage = cv2.imdecode(imBytes, cv2.IMREAD_COLOR)
    if iImage is None:
        return jsonify({'error': 'unable to decode image'}), 400
    result = yolov_5.infer(iImage)
    result = result[0].view(-1).int()
    res_dict = {'coordinate': result.tolist()}
    return jsonify(res_dict)


if __name__ == '__main__':
    app.run(
        host='127.0.0.1',
        port=8888,
        debug=False
    )
