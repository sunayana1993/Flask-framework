from flask import Flask
'''
It creates instance of Flask class
which will be WSGI(Web server gateway interface)
'''
#WSGI application
app=Flask(__name__)

#Basic application
#create a basic route
#creating decorator with home page
@app.route("/")
def welcome():
    return "Welcome to this Flask course"
@app.route("/index")
def index():
    return "Welcome to this index page"


#entry point of any python app
if __name__=="__main__":
    app.run(debug=True)