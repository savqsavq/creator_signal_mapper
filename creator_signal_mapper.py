import pandas as pd
from collections import Counter

titles = [
    "how to fix a synth lead",
    "mixing tricks you missed",
    "building basslines from scratch",
    "studio vlog ep3"
]
tags = ["synth lead sound", "mixing tutorial", "bassline design", "studio workflow"]

tokens = [t.split() for t in titles + tags]
flat = [word.lower() for sub in tokens for word in sub]
signals = Counter(flat)
df = pd.DataFrame(signals.items(), columns=["keyword","count"]).sort_values("count",ascending=False)
print(df.head())