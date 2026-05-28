import json
from flask import Flask, render_template, request, jsonify
from pii_extract import extract_pii

DEFAULT_INPUT_TEXT = """
My name is John Doe. I work at IBM Corp. My address is 100 SW Venice Street, Portland, OR 90033. My phone number is 888.444.3333. My date of birth is January 1, 1980. My website is https://ppi-extrator.com. My social security number is 446-77-7564.
"""

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html", default_input_text=DEFAULT_INPUT_TEXT)

@app.route("/extract", methods=["POST"])
def extract():
    data = request.get_json()
    text = data.get("text", "")

    result = extract_pii(text)

    lines = []
    for item in result:
        lines.append(f"{item['entity_type']:>20} : {item['text']}")

    return jsonify({
        "json": result,
        "formatted": "\n".join(lines)
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000, debug=True)
