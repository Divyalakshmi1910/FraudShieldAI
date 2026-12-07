from intelligence.similarity_engine import find_similar_messages


def test_similarity_search():

    message = "Your bank account will be suspended. Share your OTP now."

    result = find_similar_messages(message)

    assert result["module"] == "similarity_search"
    assert result["matches_found"] >= 1
    assert len(result["similar_messages"]) >= 1


def test_empty_message():

    try:
        find_similar_messages("")
        assert False

    except ValueError:
        assert True