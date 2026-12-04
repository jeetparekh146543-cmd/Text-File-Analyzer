import re
from collections import Counter

def prepare_words(text):
    return re.findall(r"[A-Za-z0-9]+(?:'[A-Za-z0-9]+)?", text.lower())

def word_counts(text):
    return Counter(prepare_words(text))

def unique_sorted_words(text):
    return sorted(set(prepare_words(text)))
