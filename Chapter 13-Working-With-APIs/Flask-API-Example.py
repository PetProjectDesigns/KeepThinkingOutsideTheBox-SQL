# Import requests
from flask import Flask, request, jsonify

# Step 1: Initialize Flask application
app = Flask(__name__)

# Step 2: Add some sample data (list of to-do items)
todos = [
    {"id": 1, "title": "Buy groceries", "completed": False},
    {"id": 2, "title": "Walk the dog", "completed": True}
]
# Step 3: GET all to-do items
@app.route("/todos", methods=["GET"])
def get_todos():
    return jsonify(todos)

# Step 4: Route to POST (add) a new to-do item
@app.route("/todos", methods=["POST"])
def add_todo():
    # Extract JSON data sent (new to-do item)
    new_todo = request.json

    # Assign a unique ID (increment by the current list length)
    new_todo["id"] = len(todos) + 1

    # Append the new to-do item to the list
    todos.append(new_todo)

    # Return the newly added to-do item as a JSON response with status code 201 (Created)
    return jsonify(new_todo), 201

@app.route("/")
def home():
    return "<h1>Welcome to the To-Do API</h1><p>Go to <a href='/todos'>/todos</a> to see the data.</p>"

# Step 5: Main entry point...Run the Flask application in debug mode
if __name__ == "__main__":
    app.run(debug=False)