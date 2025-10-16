import re
from collections import Counter

stopwords = {"and","or","for","to","in","a","the","of","on","from"}

def clean_text(text):
    text = re.sub(r'[^a-zA-Z\s]', '', text)
    text = text.lower().strip()
    tokens = [w for w in text.split() if w not in stopwords]
    return tokens

def flatten(list_of_lists):
    return [w for sub in list_of_lists for w in sub]

def word_counts(texts):
    all_tokens = flatten([clean_text(t) for t in texts])
    return Counter(all_tokens)