from flask import Flask, request, jsonify, redirect, url_for, render_template
import json
import pymongo

app = Flask(__name__)

# PART 1: The API Route (This is working for you now!)
@app.route('/api')
def get_data():
    file = open('data.json', 'r')
    data = json.load(file)
    file.close()
    return jsonify(data)

# PART 2: The MongoDB Connection
# Replace the string below with your ACTUAL connection string from image_6e5a78.png
MONGO_URI = "mongodb+srv://dummy:1234@cluster0.uobmqgo.mongodb.net/?appName=cluster0"
client = pymongo.MongoClient(MONGO_URI)
db = client.assignment_db
collection = db.submissions

# Simple route to show a form so you can click "Submit"
@app.route('/')
def home():
    return '''
        <form action="/submit" method="POST">
            <input type="text" name="name" placeholder="Enter Name">
            <button type="submit">Submit Data</button>
        </form>
    '''

@app.route('/submit', methods=['POST'])
def submit():
    data = dict(request.form)
    collection.insert_one(data) # This will now talk to ATLAS, not localhost
    return redirect(url_for('success'))

@app.route('/success')
def success():
    return "<h1>Data submitted successfully</h1>"

if __name__ == '__main__':
    app.run(port=9000, debug=True)