
from flask import Flask,render_template
import datetime

# New Flask object - app
app = Flask(__name__) # name vsebuje ime trenutnega modula

# Controller or HANDLER
# Root 
@app.route("/")
def index():
    current_year = datetime.datetime.now().year
    greeting ="Hello user!"

    return render_template("index.html", greeting=greeting, current_year=current_year)
 
@app.route("/contact")
def contact():
    return render_template("contact.html")

@app.route("/gallery")
def gallery():
    return render_template("gallery.html")

@app.route("/aboutus")
def aboutus():
    return render_template("aboutus.html")

@app.route("/order")
def order():
    return render_template("order.html")

if __name__ == "__main__":
    app.run()