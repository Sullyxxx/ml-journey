import gensim.downloader as api
import numpy as np
from cosine import cosine
model = api.load("word2vec-ruscorpora-300")

print(model.most_similar(
    ["король_NOUN"],
    topn=5))