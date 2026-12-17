from flask import Flask, jsonify
from pymongo import MongoClient


app = Flask(__name__)
mongo_uri = "mongodb+srv://caspernstrand_db_user:Idaserine94@cluster0.2hlq1le.mongodb.net/"
client = MongoClient(mongo_uri)
db = client["BleachDB"]
collection = db["characters"]
    
@app.route("/")
def index():
    return "Flask + MongoDB is running. Try GET /ping-db"


@app.route("/character")
def get_character():
    character = collection.find_one()

    if character:
        character["_id"] = str(character["_id"])
        return jsonify(character)

    return jsonify({"error": "Character not found"}), 404


@app.route("/quote")
def get_quote():
    return "hei"

@app.route("/search?name=<name>")
def search_character(name):
    return "hei"

if __name__ == "__main__":
    app.run(debug=True)