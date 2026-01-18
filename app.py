from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/check", methods=["POST"])
def check_leap_year():
    try:
        year = int(request.form.get("year"))

        if year <= 0:
            return render_template("index.html", error="Please enter a valid year.")

        is_leap = (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)

        if is_leap:
            result = f"{year} is a Leap Year "
        else:
            result = f"{year} is NOT a Leap Year "

        return render_template("index.html", result=result)

    except (ValueError, TypeError):
        return render_template("index.html", error="Please enter a valid number.")

if __name__ == "__main__":
    app.run(debug=True)
