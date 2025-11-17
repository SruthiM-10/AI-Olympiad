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

# NLP Sentence Manipulations (I) - Code Walkthrough
def sentenceToWords(string: str):
    print(string.split())

# NLP Word Computations - Code Walkthrough
def countWordsInSentence(val: str):
    print(len(val.split())) # 8

# NLP Sentence Manipulations (II) - Code Walkthrough
def reverseSentence(inputText):
    words = inputText.split()
    reverseWords = [word[::-1] for word in words[::-1]]
    print(reverseWords)

if __name__ == "__main__":
    val = "There is great value for antique collection always"
    reverseSentence(val)