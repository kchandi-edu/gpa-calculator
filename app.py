from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/calculator", methods=["GET", "POST"])
def calculator():
    gpa = None
    if request.method == "POST":
        points = 0
        units = 0
        for i in range(1, 6):
            grade = float(request.form["grade" + str(i)])
            credits = float(request.form["units" + str(i)])
            points += grade * credits
            units += credits
        if units > 0:
            gpa = round(points / units, 2)
    return render_template("calculator.html", gpa=gpa)

@app.route("/about")
def about():
    return render_template("about.html")

if __name__ == "__main__":
    app.run(debug=True)
