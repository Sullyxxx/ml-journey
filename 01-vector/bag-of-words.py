import numpy as np
from cosine import cosine as cos
from sklearn.feature_extraction.text import CountVectorizer
texts=[
    "Кошка сидела у окна и наблюдала за птицами.На улице светило солнце, а ветер качал деревья.",

    "Программист изучал Python и машинное обучение. Он написал программу для анализа текстов и обработки данных.",

    "Футболисты тренировались на стадионе перед важным матчем.Тренер объяснял команде новую стратегию игры.",

    "Путешественники отправились в горы ранним утром.Они любовались природой, красивыми лесами и высокими вершинами.",

    "Собака играла во дворе и бегала за птицами.Хозяин наблюдал за ней из окна дома."
]
vectorize=CountVectorizer()

X = vectorize.fit_transform(texts).toarray()

for i in range(len(texts)):
    for j in range(i + 1, len(texts)):
        similarity = cos(X[i], X[j])
        print(f"Тексты {i+1} и {j+1}: {similarity:.3f}")