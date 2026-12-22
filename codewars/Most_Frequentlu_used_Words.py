
import re
from collections import Counter

def top_3_words(text):
    # Step 1: Convert everything to lowercase
    text = text.lower()

    # Step 2: Find all valid words
    words = re.findall(r"[a-z']+", text)

    # Step 3: Remove words containing only apostrophes
    words = [word for word in words if word.strip("'")]

    # Step 4: Count how many times each word appears
    word_counts = Counter(words)

    # Step 5: Get the three most common words
    top_words = word_counts.most_common(3)

    # Step 6: Return only the words, not their counts
    return [word for word, count in top_words]
