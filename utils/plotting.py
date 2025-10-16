import matplotlib.pyplot as plt

def plot_top_keywords(df, n=10, fname="keyword_counts.png"):
    top = df.head(n)
    plt.figure(figsize=(8,4))
    plt.bar(top["keyword"], top["count"], color="#b8a278")
    plt.title("Top Keywords")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.savefig(fname)
    print("saved ->", fname)