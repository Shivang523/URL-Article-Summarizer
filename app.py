from flask import Flask, render_template, request
from utils import get_article, summarize_text

app = Flask(__name__)

@app.route("/", methods=["GET"])
def home():
    return render_template("index.html")


@app.route("/summarize", methods=["GET", "POST"])
def summarize():

    if request.method == "POST":

        url = request.form["url"]

        article = get_article(url)
        if article is None:

            return render_template(
                "result.html",
                url=url,
                summary="Unable to fetch the article. Please enter a valid URL."
            )

        summary = summarize_text(article)

        return render_template(
            "result.html",
            url=url,
            summary=summary
        )

    return render_template("index.html")


if __name__ == "__main__":
    app.run(debug=False)