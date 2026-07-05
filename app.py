import os
from flask import Flask, render_template, request, jsonify
from werkzeug.utils import secure_filename
from ocr import extract_text_from_image

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg", "webp"}

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/extract", methods=["POST"])
def extract():
    if "image" not in request.files:
        return jsonify({
            "success": False,
            "message": "No image uploaded."
        })

    file = request.files["image"]

    if file.filename == "":
        return jsonify({
            "success": False,
            "message": "Please select an image."
        })

    if not allowed_file(file.filename):
        return jsonify({
            "success": False,
            "message": "Only PNG, JPG, JPEG, and WEBP files are allowed."
        })

    filename = secure_filename(file.filename)
    filepath = os.path.join(app.config["UPLOAD_FOLDER"], filename)
    file.save(filepath)

    extracted_text = extract_text_from_image(filepath)

    return jsonify({
        "success": True,
        "text": extracted_text
    })


if __name__ == "__main__":
    app.run(debug=True)