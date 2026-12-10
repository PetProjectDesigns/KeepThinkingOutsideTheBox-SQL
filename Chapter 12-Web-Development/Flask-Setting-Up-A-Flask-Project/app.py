from flask import Flask, render_template

# Initialize the Flask application
app = Flask(__name__)

# Route for the Home page - renders the HTML file
@app.route("/")
def home():
    return render_template("index.html")

# Route for the About page - returns a simple string
@app.route("/about")
def about():
    return "<h1>About Page</h1>"

# Start the server
if __name__ == "__main__":
    app.run(debug=True)