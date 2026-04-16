def keyword_score(expected, actual):
    expected_words = set(expected.lower().split())
    actual_words = set(actual.lower().split())

    overlap = expected_words.intersection(actual_words)

    return len(overlap) / len(expected_words)