
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

app.config["DEBUG"] = False
app.config["TESTING"] = False

tasks = []

@app.route("/")
def home():
    return render_template("index.html", tasks=tasks)

@app.route("/add", methods=["POST"])
def add_task():
    title = request.form.get("title", "").strip()

    if title:
        tasks.append(title)

    return redirect(url_for("home"))

@app.route("/health")
def health():
    return {"status": "healthy"}, 200

if __name__ == "__main__":
    app.run(debug=True)
