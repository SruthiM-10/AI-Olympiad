"""
NLP Exercises from Coding Interview Companion for AI and Deep Learning on Udemy
"""

import re
import string

class Tokenization:

    # NLP Text Pre-processing (II) - Code Walkthrough
    def remove_punctuation(self, input):
        print("input :", input)
        textWoPunctuation = "".join([char for char in input if char not in string.punctuation])
        return textWoPunctuation

    def word_tokenizer(self, input):
        return re.split(r'\W+', input)

    # for ordering trigrams below
    def sentence_tokenizer(self, input):
        exp = re.compile(r'[^\w \n]|[ \n]{2.}')
        return exp.split(input.strip().lower())

    def tokenization_test(self):
        print(string.punctuation)  # !"#$%&'()*+,-./:;<=>?@[\]^_`{|}~
        noPunc = self.remove_punctuation(
            "processing of NLP text comprises of cleaning by removal of punctuations, tokens, stopwords")
        print("output :", noPunc)
        tokens = self.word_tokenizer(noPunc)
        print("Word Tokens are: ", tokens)
        sentence_tokens = self.sentence_tokenizer(noPunc)
        print("Sentence Tokens are: ", sentence_tokens)

def stemming(regex: bool = False):
    # NLP Text Pre-processing (III)
    def stemmer(word):
        for suffix in ['ing', 'ly', 'ed', 'ous', 'ies', 'ive', 'es', 's', 'ment']:
            if word.endswith(suffix):
                return word[:-len(suffix)]

    # NLP Text Pre-processing (IV)
    import re
    def regex_stemmer(word):
        regexp = r'(.*?)(ing|ly|ed|ious|ies|ive|es|s|ment)?$'
        stemword, suffix = re.findall(regexp, word)[0]
        return stemword, suffix

    words = ["watches", "entertainment", "growing", "mangoes", "played", "lovely", "delicious"]
    for word in words:
        if regex:
            stemWord, suffix = regex_stemmer(word)
            print("stem of", "\"", word, "\" is", stemWord, "with suffix: ", suffix)
        else:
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
def naive_bigrams():
    inputText = "May is month of pink flowers and cool fruits".split()
    for idx, value in enumerate(inputText):
        if idx + 1 < len(inputText):
            print(value, inputText[idx + 1])

# NLP Text Pre-processing (VII) - Code Walkthrough
def bigrams():
    inputText = ["May is month of pink flowers"]
    bigrams = [(x, i.split()[j + 1]) for i in inputText \
               for j, x in enumerate(i.split()) if j < len(i.split()) - 1]
    print("bi-grams: ", bigrams)

# NLP Text Pre-processing (VIII) - Code Walkthrough
def naive_trigrams():
    inputText = "May is month of pink flowers and cool fruits".split()
    for idx, value in enumerate(inputText):
        if idx + 2 < len(inputText):
            print(value, inputText[idx + 1], inputText[idx + 2])

# NLP Text Pre-processing (IX) - Code Walkthrough
def most_frequent_trigram():
    text = '''I like to play chess. I like to write code.
    I am fond of chocolate. I like to paint. I am an inventor.
    I love apples.'''

    tokenizer = Tokenization()
    sentence_tokens = tokenizer.sentence_tokenizer(text)
    print("Sentence Tokens are: ", sentence_tokens)
    word_tokens = [tokenizer.word_tokenizer(words.strip()) for words in sentence_tokens if words != '']
    print("Word Tokens are: ", word_tokens)

    counter = {}
    for phrase in word_tokens:
        for idx in range(2, len(phrase)):
            trigram = ' '.join(phrase[idx - 2: idx + 1])
            print(trigram)
            counter[trigram] = counter.get(trigram, 0) + 1

    print("Most frequent trigram is: ", sorted(counter.items(), key=lambda x: x[1], reverse=True)[0][0])

if __name__ == "__main__":
    most_frequent_trigram()