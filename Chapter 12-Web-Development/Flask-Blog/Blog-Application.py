from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# In-memory post storage (dictionary with ID keys)
posts = {
    1: {"title": "First Post", "content": "Welcome to the blog!"},
    2: {"title": "Second Post", "content": "Flask makes web dev fun."}
}

# Home page: view all posts
@app.route("/")
def index():
    return render_template("index.html", posts=posts)

# Add a new post
@app.route("/add", methods=["GET", "POST"])
def add_post():
    if request.method == "POST":
        title = request.form["title"]
        content = request.form["content"]
        post_id = max(posts.keys()) + 1 if posts else 1
        posts[post_id] = {"title": title, "content": content}
        return redirect(url_for("index"))
    return render_template("add_post.html")

# Edit an existing post
@app.route("/edit/<int:post_id>", methods=["GET", "POST"])
def edit_post(post_id):
    if post_id not in posts:
        return "Post not found", 404
    if request.method == "POST":
        posts[post_id]["title"] = request.form["title"]
        posts[post_id]["content"] = request.form["content"]
        return redirect(url_for("index"))
    return render_template("edit_post.html", post=posts[post_id], post_id=post_id)

if __name__ == "__main__":
    app.run(debug=True)