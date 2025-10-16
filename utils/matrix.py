import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer

from utils.textops import clean_text, flatten

def build_tfidf_matrix(texts):
    vec = TfidfVectorizer(stop_words="english")
    tfidf = vec.fit_transform(texts)
    df = pd.DataFrame(tfidf.toarray(), columns=vec.get_feature_names_out())
    return df, vec

def build_cooccurrence(texts):
    vocab = sorted(list(set(flatten([clean_text(t) for t in texts]))))
    mat = pd.DataFrame(0, index=vocab, columns=vocab)
    for t in texts:
        words = clean_text(t)
        for i in range(len(words)):
            for j in range(i+1, len(words)):
                mat.loc[words[i], words[j]] += 1
                mat.loc[words[j], words[i]] += 1
    return mat

def similarity_matrix(texts):
    tfidf, _ = build_tfidf_matrix(texts)
    sim = np.dot(tfidf, tfidf.T)
    labels = [f"t{i+1}" for i in range(len(texts))]
    sim_df = pd.DataFrame(sim, index=labels, columns=labels)
    return sim_df
