from flask import Flask, render_template
from flask import redirect

app = Flask(__name__)

count = 0

@app.route("/")
def home():

    return render_template(
        "index.html",
        count=count
    )

@app.route("/increase")
def increase():

    global count

    count += 1

    return redirect("/")

@app.route("/decrease")
def decrease():

    global count

    count -= 1

    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)
