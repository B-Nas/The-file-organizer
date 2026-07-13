from flask import Flask, render_template, request
from organizer import organize_files

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        source = request.form["source"]
        output = request.form["output"]

        results = organize_files(source, output)
        return render_template("index.html", results=results)

    return render_template("index.html", results=None)

if __name__ == "__main__":
    app.run(debug=True)
