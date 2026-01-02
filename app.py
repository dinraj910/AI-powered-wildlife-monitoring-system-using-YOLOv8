from flask import Flask, render_template, request
import os
from inference import run_inference

app = Flask(__name__)

UPLOAD_DIR = "static/uploads"
RESULT_DIR = "static/results"

os.makedirs(UPLOAD_DIR, exist_ok=True)
os.makedirs(RESULT_DIR, exist_ok=True)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/analyze", methods=["GET", "POST"])
def analyze():
    if request.method == "POST":
        file = request.files["image"]
        img_path = os.path.join(UPLOAD_DIR, file.filename)
        file.save(img_path)

        result_image, summary = run_inference(img_path)

        return render_template(
            "result.html",
            image_path=result_image,
            summary=summary
        )

    return render_template("analyze.html")

@app.route("/methodology")
def methodology():
    return render_template("methodology.html")

@app.route("/limitations")
def limitations():
    return render_template("limitations.html")

if __name__ == "__main__":
    app.run(debug=True)
