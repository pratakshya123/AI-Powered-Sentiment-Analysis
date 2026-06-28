from flask import Flask, render_template, request
from transformers import pipeline

app = Flask(__name__)

ai = pipeline("sentiment-analysis")

@app.route("/", methods=["GET", "POST"])
def home():

    result = ""
    emoji = ""

    if request.method == "POST":

        text = request.form["text"]

        prediction = ai(text)

        result = prediction[0]["label"]

        if result == "POSITIVE":
            emoji = "😊"
        else:
            emoji = "😔"

    return render_template(
        "index.html",
        result=result,
        emoji=emoji
    )

if __name__ == "__main__":
    app.run(debug=True)