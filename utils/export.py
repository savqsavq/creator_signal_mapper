import pandas as pd

def save_frame(df, name):
    df.to_csv(name, index=False)
    print("saved:", name)

def save_similarity(df, name="text_similarity_matrix.csv"):
    df.to_csv(name, index=True)
    print("saved:", name)