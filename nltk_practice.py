import nltk
nltk.data.path.append("/Users/sruthi/PycharmProjects/AI-Olympiad/nltk_data")
from nltk.book import *
import matplotlib.pyplot as plt

def part1():
    """
    Text functions + dispersion plots
    """
    text1.concordance("monstrous")
    # exact matches + some context
    text1.similar("monstrous")
    # words in similar linguistic contexts, doesn't include monstrous
    text2.similar("monstrous")
    # can notice different contexts/usages of same word in different text
    text2.common_contexts(["monstrous", "very"])
    # contexts shared by those two words

    # dispersion plots show location of a word in the text and how many words from the beginning it appears.
    text4.dispersion_plot(["citizens", "democracy", "freedom", "duties", "America"])
    plt.show()

    text3.generate()

    text3.count("smote")

    def lexical_diversity(text):
        return len(set(text)) / len(text)  # number of distinct words

def part2():
    """
    List/String processing
    Frequency Distributions
    """
    list = ["first", "second", "third", "fourth", "fifth", "sixth"]
    print(list[:-2])

    # Practicing with Frequency Distributions!
    fdist1 = FreqDist(text1)
    print(fdist1)
    print(fdist1.most_common(50))
    print(fdist1['whale'])

    fdist2 = FreqDist(text2)
    print(fdist2)
    fdist2.plot(50, cumulative=True)
    plt.show()

    # Applications of Frequency Distributions to find long words, or which lengths of words occur the most
    fdist5 = FreqDist(text5)
    long_words = [w for w in set(text5) if len(w) > 15 and fdist5[w] > 7]
    print(sorted(long_words))

    fdist = FreqDist(len(w) for w in text5)
    print(fdist.most_common())

def exercises():
    # problem 3
    list = ["Monty", "Python"]
    print(20 * list)

    # problem 4
    print(len(set(text2)))

    # problem 22
    words = [w for w in text5 if len(w) == 4]
    fdist = FreqDist(words)
    print([w[0] for w in fdist.most_common(len(words))])

if __name__ == '__main__':
    exercises()