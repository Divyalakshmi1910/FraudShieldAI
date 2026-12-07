from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from datetime import datetime, timezone


SAMPLE_MESSAGES = [
    "Your bank account will be blocked. Verify your OTP immediately.",
    "Congratulations! You have won a prize. Claim your reward now.",
    "Your package delivery has failed. Click the link to reschedule.",
    "Your account will be suspended. Share your OTP immediately.",
    "Your electricity connection will be disconnected. Pay your bill now."
]


def find_similar_messages(new_message):

    if not isinstance(new_message, str) or not new_message.strip():
        raise ValueError("Please provide a valid message.")

    vectorizer = TfidfVectorizer()

    all_messages = SAMPLE_MESSAGES + [new_message]

    vectors = vectorizer.fit_transform(all_messages)

    similarities = cosine_similarity(
        vectors[-1],
        vectors[:-1]
    )[0]

    matches = []

    for index, score in enumerate(similarities):

        if score >= 0.15:

            matches.append({
                "message": SAMPLE_MESSAGES[index],
                "similarity_score": round(float(score) * 100, 2)
            })

    matches.sort(
        key=lambda item: item["similarity_score"],
        reverse=True
    )

    return {
        "module": "similarity_search",
        "matches_found": len(matches),
        "similar_messages": matches,
        "explanation": (
            "Similar wording was found in previous sample submissions."
            if matches
            else "No sufficiently similar sample messages were found."
        ),
        "timestamp": datetime.now(timezone.utc).isoformat()
    }