"""
NLP Exercises from Coding Interview Companion for AI and Deep Learning on Udemy
"""

# NLP Vectorization : Math - Question Drive
def vectorization():
    from sklearn.feature_extraction.text import CountVectorizer
    corpus = [
        "this is the first doc",
        "this document is the second doc",
        "And this is third one",
        "Is this the first document?"
    ]
    vectorizer = CountVectorizer()
    X = vectorizer.fit_transform(corpus)
    print(vectorizer.get_feature_names_out())
    print(X.toarray())