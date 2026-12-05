[![make.fun · u-stephenc98-the-hundred-play-pitch-jam-03cea4bd](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd?utm_source=github&utm_medium=readme&utm_campaign=u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)
[![make.fun · u-stephenc98-the-hundred-play-pitch-jam-03cea4bd rank](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/eager-otter-56/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/rank.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd?utm_source=github&utm_medium=readme&utm_campaign=u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)
[![make.fun · u-stephenc98-the-hundred-play-pitch-jam-03cea4bd reward](https://make.fun/badge/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/eager-otter-56/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd/reward.svg)](https://make.fun/bounty/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd?utm_source=github&utm_medium=readme&utm_campaign=u-stephenc98-the-hundred-play-pitch-jam-03cea4bd)

# Wrong Address — The Hundred-Play Pitch Jam

A four-line pitch for an original game: you are the only courier in a town where
every address is a lie. Grab a parcel, read its wrong label, sprint to the house
it names, and the resident shouts the real address from an upstairs window before
your timer runs out. Every run reshuffles the street names, and the residents
remember your mistakes — regulars leave traps, shortcuts, and one very patient dog.

The pitch was chosen by the standard API-diagnosis loop: two drafts diagnosed by
both Groq models (openai/gpt-oss-120b and qwen/qwen3.8-27b), cross-ranked, then
verified head-to-head — "Wrong Address" beat the "Magneto Maze" candidate 3–1
(both models, both label orders). Full record:
`api-review/dec03/u-stephenc98-the-hundred-play-pitch-jam-03cea4bd.md`.

`main.py` writes the pitch to `$MAKEFUN_OUTPUT_DIR/entry.txt` (395 characters,
69 words, 4 lines) with in-program gate assertions.
