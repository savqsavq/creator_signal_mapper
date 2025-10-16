import pandas as pd
from utils.textops import word_counts
from utils.matrix import build_cooccurrence, similarity_matrix
from utils.plotting import plot_top_keywords
from utils.export import save_frame, save_similarity

titles = [
    "how to fix a synth lead",
    "mixing tricks you missed",
    "building basslines from scratch",
    "studio vlog ep3",
    "sound design walkthrough",
    "fixing muddy low end in a mix",
    "layering synths for width",
    "reverb tips and tricks"
]

tags = [
    "synth lead sound",
    "mixing tutorial",
    "bassline design",
    "studio workflow",
    "sound design",
    "mix cleanup",
    "low end mixing",
    "music production"
]

combined = titles + tags
freqs = word_counts(combined)
kw_df = pd.DataFrame(freqs.items(), columns=["keyword","count"]).sort_values("count", ascending=False)

print("top keywords:")
print(kw_df.head(10))

plot_top_keywords(kw_df)
save_frame(kw_df, "keyword_frequencies.csv")

co_mat = build_cooccurrence(combined)
print("co-occurrence sample:")
print(co_mat.iloc[:6,:6])

sim_df = similarity_matrix(combined).round(2)
print("pairwise similarity:")
print(sim_df)
save_similarity(sim_df)