from flask import Flask

# 1. Initialize the Flask application
app = Flask(__name__)

# 2. Define a "Route" for the home page (the / address)
@app.route("/")
def home():
    return "<h1>Hello, World!</h1><p>My Flask app is running.</p>"

# 3. Define another route just for fun
@app.route("/about")
def about():
    return "This is the About page!"

# 4. Start the server
if __name__ == "__main__":
    app.run(debug=True)