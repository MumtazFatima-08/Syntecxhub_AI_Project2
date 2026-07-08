from lexicon import POSITIVE_WORDS, NEGATIVE_WORDS

def analyze_sentiment(cleaned_text):
    """Calculates whether the text has positive or negative weight."""
    pos_score = sum(1 for word in POSITIVE_WORDS if word in cleaned_text)
    neg_score = sum(1 for word in NEGATIVE_WORDS if word in cleaned_text)
    
    # Returns True for Positive, False for Negative
    if pos_score >= neg_score and (pos_score > 0 or neg_score == 0):
        return True
    return False