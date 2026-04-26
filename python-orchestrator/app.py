from flask import Flask, request, jsonify
from services.llm_service import review_code

app = Flask(__name__)

@app.route("/", methods=["GET"])
def health():
    return jsonify({"status": "ok"}), 200

@app.route("/review", methods=["POST"])
def review():
    data = request.json
    code = data.get("code", "")

    result = review_code(code)

    return jsonify(result)

if __name__ == "__main__":
    app.run(port=5014, debug=True)