from flask import Flask, render_template, request

from youtube_api import get_comments

from sentiment import (
    analyze_sentiment,
    classify_intent
)

app = Flask(__name__)


def extract_video_id(url):

    if "v=" in url:

        video_id = url.split("v=")[1]
        video_id = video_id.split("&")[0]

        return video_id

    elif "youtu.be/" in url:

        video_id = url.split("youtu.be/")[1]
        video_id = video_id.split("?")[0]

        return video_id

    else:
        return None


@app.route("/", methods=["GET", "POST"])
def home():

    results = []

    sentiment_counts = {}

    intent_counts = {}

    if request.method == "POST":

        url = request.form["url"]

        video_id = extract_video_id(url)

        if video_id:

            comments = get_comments(video_id)

            for comment in comments:

                sentiment = analyze_sentiment(comment)

                intent = classify_intent(comment)

                # Count sentiments
                sentiment_counts[sentiment] = (
                    sentiment_counts.get(sentiment, 0) + 1
                )

                # Count intents
                intent_counts[intent] = (
                    intent_counts.get(intent, 0) + 1
                )

                results.append({

                    "comment": comment,

                    "sentiment": sentiment,

                    "intent": intent
                })

    return render_template(

        "index.html",

        results=results,

        sentiment_counts=sentiment_counts,

        intent_counts=intent_counts
    )


if __name__ == "__main__":
    app.run(debug=False)