from flask import Flask, request
from datetime import datetime
from dateutil.relativedelta import relativedelta

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():

    result = ""

    if request.method == "POST":

        day = int(request.form["day"])
        month = int(request.form["month"])
        year = int(request.form["year"])

        birth_date = datetime(year, month, day)
        now = datetime.now()

        diff = relativedelta(now, birth_date)

        total_days = (now - birth_date).days
        total_hours = total_days * 24
        total_minutes = total_hours * 60

        next_birthday = datetime(now.year, month, day)

        if next_birthday < now:
            next_birthday = datetime(now.year + 1, month, day)

        birthday_countdown = next_birthday - now

        result = f"""
        <div class='result'>
            <h2>Your Age</h2>

            <p><b>Years:</b> {diff.years}</p>
            <p><b>Months:</b> {diff.months}</p>
            <p><b>Days:</b> {diff.days}</p>

            <hr>

            <p><b>Total Days:</b> {total_days}</p>
            <p><b>Total Hours:</b> {total_hours}</p>
            <p><b>Total Minutes:</b> {total_minutes}</p>

            <hr>

            <h2>Next Birthday In</h2>

            <p>{birthday_countdown.days} days</p>
        </div>
        """

    return f"""
    <!DOCTYPE html>

    <html>

    <head>

        <title>Advanced Age Calculator</title>

        <style>

            body{{
                background:#0f0f0f;
                color:white;
                font-family:Arial;
                display:flex;
                justify-content:center;
                align-items:center;
                min-height:100vh;
                margin:0;
            }}

            .container{{
                width:75vw;
                min-height:75vh;
                background:#1b1b1b;
                border-radius:25px;
                padding:30px;
                box-shadow:0px 0px 30px cyan;
                text-align:center;
            }}

            h1{{
                color:cyan;
                font-size:40px;
            }}

            input{{
                width:80%;
                padding:15px;
                margin:10px;
                border:none;
                border-radius:15px;
                font-size:18px;
                text-align:center;
            }}

            button{{
                background:cyan;
                color:black;
                border:none;
                padding:15px 25px;
                border-radius:15px;
                font-size:20px;
                cursor:pointer;
                margin-top:15px;
            }}

            .result{{
                margin-top:30px;
                background:#262626;
                padding:20px;
                border-radius:20px;
                box-shadow:0px 0px 15px cyan;
            }}

            p{{
                font-size:20px;
            }}

            hr{{
                margin:20px;
                border:1px solid cyan;
            }}

        </style>

    </head>

    <body>

        <div class="container">

            <h1>Advanced Age Calculator</h1>

            <form method="POST">

                <input type="number" name="day" placeholder="Birth Day" required>

                <input type="number" name="month" placeholder="Birth Month" required>

                <input type="number" name="year" placeholder="Birth Year" required>

                <br>

                <button type="submit">
                    Calculate
                </button>

            </form>

            {result}

        </div>

    </body>

    </html>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)