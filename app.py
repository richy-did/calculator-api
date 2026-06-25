from flask import Flask, request, jsonify

app = Flask(__name__)


def get_numbers():
    a = float(request.args.get("a"))
    b = float(request.args.get("b"))
    return a, b


@app.route("/add")
def add():
    a, b = get_numbers()

    return jsonify({
        "a": a,
        "b": b,
        "operation": "addition",
        "result": a + b
    })


@app.route("/subtract")
def subtract():
    a, b = get_numbers()

    return jsonify({
        "a": a,
        "b": b,
        "operation": "subtraction",
        "result": a - b
    })


@app.route("/multiply")
def multiply():
    a, b = get_numbers()

    return jsonify({
        "a": a,
        "b": b,
        "operation": "multiplication",
        "result": a * b
    })


@app.route("/divide")
def divide():
    a, b = get_numbers()

    if b == 0:
        return jsonify({
            "error": "Division by zero is not allowed"
        }), 400

    return jsonify({
        "a": a,
        "b": b,
        "operation": "division",
        "result": a / b
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)