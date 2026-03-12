from flask import Flask, jsonify, request

app = Flask(__name__)

calls = []

def get_data(data):
    global calls
    calls = data

@app.route("/calls")

def list_calls():

    min_amount = request.args.get("min_amount", type=float)

    result = calls

    if min_amount:
        result = [
            c for c in calls
            if c["amount"] and c["amount"] >= min_amount
        ]

    return jsonify(result)