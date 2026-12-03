from flask import Flask, render_template, request

app=Flask(__name__)

@app.route("/")
def home():
   return "This is Flask home"

@app.route("/index")
def index():
   return render_template("index.html")

@app.route("/about")
def about():
   return render_template("about.html")

@app.route("/form",methods=["GET","POST"])
def form():
   if request.method == 'POST':
      name=request.form['name']
      return f"<h2>Hello, {name}!</h2>"
      
   return render_template("form.html")

#variable rule 
@app.route("/success/<int:score>")
def success(score):
   res=""
   if score>=50:
      res="PASS"
   else:
      res="FAIL"
   
   return render_template('result.html',results=res)



if __name__=="__main__":
   app.run(debug=True)   