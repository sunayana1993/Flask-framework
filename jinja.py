#Building URL dynamically
#Variable rule
#jinja2 template

from flask import Flask, render_template, request,url_for,redirect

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

@app.route("/successres/<int:score>")
def success(score):
    res=""
    if score > 50:
       res="PASS"
    else:
        res="FAIL"
    exp={"score":str(score),'res':res}
       
    return render_template('result.html',results=exp)

@app.route('/submit',methods=['POST','GET'])
def submit():
    total_score=0
    if request.method=='POST':
        science=float(request.form['Science'])
        maths=float(request.form['Maths'])
        Ci=float(request.form['C'])
        total_score=(science+maths+Ci)/3
    
    return redirect(url_for('successres',res=total_score))
    


if __name__ == "__main__":
    app.run(debug=True)