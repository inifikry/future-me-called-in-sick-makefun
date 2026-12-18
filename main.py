"""The Funniest Excuse for Missing a Meeting (make.fun bounty entry).

Writes one English sentence (17 words) to /output/entry.txt: the excuse
that won a proxy-judge tournament run with the brief these rules publish.
"""

import os

LINE = "I put it in my calendar under 'future me's problem,' and future me just called in sick."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
