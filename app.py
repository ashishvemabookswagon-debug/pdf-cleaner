from flask import Flask, render_template, request, send_file
from PyPDF2 import PdfReader, PdfWriter
import os

app = Flask(__name__)
UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/upload", methods=["POST"])
def upload_file():
    file = request.files["pdf"]
    input_path = os.path.join(UPLOAD_FOLDER, file.filename)
    output_path = os.path.join(UPLOAD_FOLDER, "cleaned_" + file.filename)

    file.save(input_path)

    reader = PdfReader(input_path)
    writer = PdfWriter()

    for page in reader.pages:
        text = page.extract_text()
        if text and text.strip():
            writer.add_page(page)

    with open(output_path, "wb") as f:
        writer.write(f)

    return send_file(output_path, as_attachment=True)

if __name__ == "__main__":
    app.run(debug=True)
