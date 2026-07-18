from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route("/calculate", methods=["POST"])
def calculate():
    data = request.get_json()
    a    = data.get("a")
    b    = data.get("b")
    op   = data.get("op")

    if op == "add":      result = a + b
    elif op == "sub":    result = a - b
    elif op == "mul":    result = a * b
    elif op == "div":
        if b == 0:
            return jsonify({"error": "Cannot divide by zero"}), 400
        result = a / b
    else:
        return jsonify({"error": "Unknown operation"}), 400

    return jsonify({"result": result})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)

