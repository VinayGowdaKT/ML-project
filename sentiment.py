import emoji

from vaderSentiment.vaderSentiment import (
    SentimentIntensityAnalyzer
)

analyzer = SentimentIntensityAnalyzer()


# ---------------------------------
# SENTIMENT ANALYSIS
# ---------------------------------

def analyze_sentiment(comment):

    processed_comment = emoji.demojize(comment)

    score = analyzer.polarity_scores(
        processed_comment
    )

    compound = score["compound"]

    lower_comment = comment.lower()


    # Strong positive emojis

    positive_emojis = [

    "💯",
    "✅",
    "✨",
    "🎉",
    "😜",
    "😎",
    "🥳"

    ]
    for emo in positive_emojis:

     if emo in comment:
        compound += 0.5

    # ---------------------------------
    # GEN Z / EMOJI TUNING
    # ---------------------------------

    if "💀" in comment:
        compound += 0.4

    if "🔥" in comment:
        compound += 0.5

    if "🥹" in comment:
        compound += 0.5

    if "❤️" in comment:
        compound += 0.6

    if "😍" in comment:
        compound += 0.7

    if "🤡" in comment:
        compound -= 0.6

    if "😡" in comment:
        compound -= 0.7

    if "😭" in comment:
        compound += 0.2

    if "goated" in lower_comment:
        compound += 0.7

    if "mid" in lower_comment:
        compound -= 0.5

    if "masterpiece" in lower_comment:
        compound += 0.8

    if "cringe" in lower_comment:
        compound -= 0.7

    # ---------------------------------
    # CONTRAST / MIXED FEEDBACK
    # ---------------------------------

    criticism_phrases = [

        "should change",
        "could be better",
        "not good",
        "needs improvement",
        "however",
        "but",
        "except",
        "still",
        "although"

    ]

    positive_words = [

        "good",
        "great",
        "awesome",
        "nice",
        "amazing",
        "love",
        "best"

    ]

    mixed_detected = False

    for pos_word in positive_words:

        if pos_word in lower_comment:

            for phrase in criticism_phrases:

                if phrase in lower_comment:

                    mixed_detected = True

                    # Reduce positivity strongly
                    compound -= 0.7

    # ---------------------------------
    # EMOTIONAL LANGUAGE DETECTION
    # ---------------------------------

    emotional_words = [

        "deep",
        "feel",
        "emotional",
        "heart",
        "pain",
        "love",
        "miss",
        "cry",
        "touching",
        "beautiful",
        "payr",
        "yaar",
        "yarr"

    ]

    for word in emotional_words:

        if word in lower_comment:
            compound += 0.3

    # ---------------------------------
    # FINAL SENTIMENT
    # ---------------------------------

    if mixed_detected:
        return "Mixed"

    if compound >= 0.05:
        return "Positive"

    elif compound <= -0.05:
        return "Negative"

    else:
        return "Neutral"


# ---------------------------------
# INTENT CLASSIFICATION
# ---------------------------------

def classify_intent(comment):

    text = comment.lower()

    # ---------------------------------
    # QUESTION
    # ---------------------------------

    if "?" in text:
        return "Question"

    # ---------------------------------
    # SUGGESTION
    # ---------------------------------

    suggestion_words = [

        "should",
        "please make",
        "can you",
        "would like",
        "next video",
        "improve"

    ]

    for word in suggestion_words:

        if word in text:
            return "Suggestion"

    # ---------------------------------
    # APPRECIATION
    # ---------------------------------

    appreciation_words = [

        "awesome",
        "great",
        "amazing",
        "helpful",
        "love",
        "best",
        "fire",
        "goated",
        "masterpiece",
        "🔥",
        "❤️",
        "😍"

    ]

    for word in appreciation_words:

        if word in text:
            return "Appreciation"

    # ---------------------------------
    # TOXIC
    # ---------------------------------

    toxic_words = [

        "worst",
        "trash",
        "hate",
        "idiot",
        "stupid",
        "cringe",
        "🤡",
        "useless"

    ]

    for word in toxic_words:

        if word in text:
            return "Toxic"

    # ---------------------------------
    # HUMOR / MEME
    # ---------------------------------

    meme_words = [

        "💀",
        "😭",
        "lol",
        "lmao",
        "bro",
        "🗿",
        "rofl"

    ]

    for word in meme_words:

        if word in text:
            return "Humor/Meme"

    # ---------------------------------
    # EMOTIONAL
    # ---------------------------------

    emotional_words = [

        "deep",
        "feel",
        "emotional",
        "heart",
        "pain",
        "touching",
        "beautiful",
        "love",
        "payr",
        "yaar",
        "🥹"

    ]

    for word in emotional_words:

        if word in text:
            return "Emotional"

    # ---------------------------------
    # OPINION
    # ---------------------------------

    opinion_words = [

        "i think",
        "personally",
        "in my opinion",
        "according to me"

    ]

    for word in opinion_words:

        if word in text:
            return "Opinion"

    # ---------------------------------
    # EXCITEMENT
    # ---------------------------------

    if text.count("!") >= 2:
        return "Excitement"

    return "General"