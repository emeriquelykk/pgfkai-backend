from flask import Flask, jsonify
from pymongo import MongoClient
from flask_cors import CORS

app = Flask(__name__)

CORS(app)

client = MongoClient(
    "mongodb+srv://itadmin_db_user:zqwvBa98bejpdCuG@cluster0.jj2fkdn.mongodb.net/?retryWrites=true&w=majority"
)

db = client["pgfkai"]

recipes_collection = db["recipes"]

@app.route('/')
def home():
    return jsonify({
        "message": "PGFKAI Backend Running"
    })

@app.route('/recipes')
def recipes():

    recipes = []

    for recipe in recipes_collection.find({}, {'_id': 0}):

        recipes.append(recipe)

    return jsonify(recipes)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)