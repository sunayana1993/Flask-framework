#Building URL dynamically
#Variable rule
#jinja2 template

from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def welcome():
    return "<html><h1>Welcome to Flask Technologies</h1></html>"

@app.route("/index")
def index():
    return render_template("index.html")

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/form", methods=["GET", "POST"])
def form():
    if request.method == 'POST':
        name = request.form['name']
        return f"<h2>Hello, {name}!</h2>"

    return render_template("form.html")

@app.route("/success/<score>")
def success(score):
    return "The marks you got is "+ score

if __name__ == "__main__":
    app.run(debug=True)