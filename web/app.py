from flask import Flask, Response
import cv2

app = Flask(__name__)

camera = cv2.VideoCapture(0)

def generate_frames():
    while True:
        success, frame = camera.read()

        if not success:
            break

        success, buffer = cv2.imencode(".jpg", frame)

        if not success:
            continue

        frame = buffer.tobytes()

        yield (
            b"--frame\r\n"
            b"Content-Type: image/jpeg\r\n\r\n" + frame + b"\r\n"
        )

@app.route("/")
def index():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="UTF-8">
        <title>RC Car - Live Feed</title>
        <style>
            body {
                background: #101010;
                color: #eeeeee;
                font-family: monospace;
                text-align: center;
                margin: 30px;
            }
            h1 {
                font-size: 24px;
                letter-spacing: 3px;
            }
            img {
                width: 800px;
                max-width: 95%;
                border: 2px solid #333;
            }
            .live {
                color: #32d974;
                font-size: 14px;
                letter-spacing: 2px;
            }
            footer {
                color: #888;
                margin-top: 15px;
                font-size: 13px;
            }
        </style>
    </head>
    <body>
        <h1>RC CAR — LIVE FEED</h1>
        <p class="live">● LIVE | ONBOARD CAMERA</p>
        <img src="/video">
        <footer>
            Raspberry Pi 4 / PCA9685 / C / Flask
        </footer>
    </body>
    </html>
    """

@app.route("/video")
def video():
    return Response(
        generate_frames(),
        mimetype="multipart/x-mixed-replace; boundary=frame"
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
