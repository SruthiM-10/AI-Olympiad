"""
NLP Exercises from Coding Interview Companion for AI and Deep Learning on Udemy
"""

# NLP Warmup Exercise (I) - Code Walkthrough
def stringConcatenation():
    val = "0"
    input = ["T"]
    print(val + ": " + input[0] + "\n")
    print(val, ": ", input[0], end = "\n") # these two give same result but only if val is String

# NLP Warmup Exercise (II) - Code Wake Through
def ends():
    val = "010101"
    print(val.startswith("01")) # True
    print(val.endswith("01")) # True

# NLP Word Computations - Code Walkthrough
def countWordsInSentence():
    val = "There is great value for antique collection always"
    print(len(val.split())) # 8

# NLP Text Pre-processing (II) - Code Walkthrough
def tokenization():
    import string
    print(string.punctuation) # !"#$%&'()*+,-./:;<=>?@[\]^_`{|}~

    def removePunctuation(input):
        print("input :", input)
        textWoPunctuation = "".join([char for char in input if char not in string.punctuation])
        return textWoPunctuation

    noPunc = removePunctuation("processing of NLP text comprises of cleaning by removal of punctuations, tokens, stopwords")
    print("output :", noPunc)

    import re
    def tokenizer(input):
        return re.split(r'\W+', input)
    tokens = tokenizer(noPunc)
    print("Tokens are: ", tokens)

# NLP Text Pre-processing (III)
def stemming():
    def stemmer(word):
        for suffix in ['ing', 'ly', 'ed', 'ous', 'ies', 'ive', 'es', 's', 'ment']:
            if word.endswith(suffix):
                return word[:-len(suffix)]
    words = ["watches", "entertainment", "growing", "mangoes", "played", "lovely", "delicious"]
    for word in words:
        stemWord = stemmer(word)
        print("stem of word", word, "is", stemWord, end = "\n")

    # this is the original implementation of the Porter Stemmer

    import nltk
    porter = nltk.PorterStemmer()
    print([porter.stem(word) for word in words])

# NLP Text Pre-processing (V)
def stopwords():
    import nltk
    import re

    nltk.data.path.append("/Users/sruthi/PycharmProjects/AI-Olympiad/nltk_data")
    stopwords = nltk.corpus.stopwords.words('english')
   #  print(stopwords)
    def remove_stopwords(inputText):
        noSwText = [word for word in inputText if word not in stopwords]
        return noSwText

    inputText = "grapes are sweet and sour"
    final_tokens = re.split(r"\W+", inputText)
    final_tokens = remove_stopwords(final_tokens)
    print("output :", final_tokens)

# NLP Text Pre-processing (VI) - Code Walkthrough
def bigrams():
    inputText = "May is month of pink flowers and cool fruits".split()
    for idx, value in enumerate(inputText):
        if idx + 1 < len(inputText):
            print(value, inputText[idx + 1])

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

if __name__ == "__main__":
    vectorization()