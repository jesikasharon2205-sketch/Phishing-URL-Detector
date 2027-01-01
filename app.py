
from flask import Flask, render_template, request
from detector import analyse_url

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def home():

    result = None
    entered_url = ""

    if request.method == "POST":

        entered_url = request.form.get(
            "url", ""
        )

        if len(entered_url) > 2048:
            result = {
                "valid": False,
                "score": 0,
                "risk": "Invalid URL",
                "reasons": ["URL is too long."]
            }

        else:
            result = analyse_url(entered_url)

    return render_template(
        "index.html",
        result=result,
        entered_url=entered_url
    )


if __name__ == "__main__":
    app.run(debug=True)
