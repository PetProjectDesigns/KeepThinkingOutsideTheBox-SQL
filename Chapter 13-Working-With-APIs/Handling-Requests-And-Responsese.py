from flask import Flask, request, jsonify, make_response

app = Flask(__name__)

@app.route("/greet", methods=["GET"])
def greet():
    # I replaced the 'invisible' spaces here with standard Python indentation
    name = request.args.get("name", "Guest")
    response = {"message": f"Hello, {name}!"}
    return make_response(jsonify(response), 200)

if __name__ == "__main__":
    app.run(debug=False)