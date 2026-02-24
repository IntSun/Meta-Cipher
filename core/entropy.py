
from collections import Counter
from math import log2

def calculate_entropy(text):
    freq = Counter(text)
    total = len(text)
    entropy = 0
    for count in freq.values():
        p = count / total
        entropy -= p * log2(p)
    return entropy