# Import Flask modules
from flask import Flask, request, jsonify, make_response


# Step 1: Initialize Flask application
app = Flask(__name__)

# Step 2: Add some sample data (list of to-do items)
books = [
    {"id": 1, "title": "1984", "author": "George Orwell"},
    {"id": 2, "title": "To Kill a Mockingbird", "author": "Harper Lee"}
]

# Step 3: GET all to-do items
@app.route("/books", methods=["GET"])
def get_books():
    return jsonify(books)

# Step 4: Route to POST (add) a new book
@app.route("/books", methods=["POST"])
def add_book():
    new_book = request.json
    new_book["id"] = len(books) + 1
    books.append(new_book)
    return jsonify(new_book), 201

@app.route("/")
def home():
    return "<h1>Welcome to the your own book API</h1><p>Go to <a href='/books'>/books</a> to see the data.</p>"

# Step 5: Run the Flask application in debug mode
if __name__ == "__main__":
    app.run(debug=False)