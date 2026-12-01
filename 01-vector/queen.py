import gensim.downloader as api

model = api.load("word2vec-ruscorpora-300")

print(model.most_similar(
    positive=["король_NOUN","женщина_NOUN"],
    negative=["мужчина_NOUN"],
    topn=1))