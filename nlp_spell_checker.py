"""
NLP Exercises from Coding Interview Companion for AI and Deep Learning on Udemy
"""

ALPHABETS = 26

class trieNode:
    def __init__(self):
        self.children = [None] * ALPHABETS
        self.isEnd = False

class Trie:
    def __init__(self):
        self.root = trieNode()

    def charToIndex(self, ch):
        return ord(ch) - ord('a')

    def insert(self, word):
        # compute word length
        walker = self.root
        for level in range(len(word)):
            # find the position of the character in the trie's node
            index = self.charToIndex(word[level])
            if not walker.children[index]:
                walker.children[index] = trieNode()
            walker = walker.children[index]
        walker.isEnd = True # in place modification

    def lookup(self, word):
        walker = self.root
        for level in range(len(word)):
            index = self.charToIndex(word[level])
            if not walker.children[index]:
                return False
            walker = walker.children[index]
        return walker is not None and walker.isEnd == True
            # Truth values are considered as 1

def driver():

    # Input keys (eg: words of dictionary)
    keys = ["book", "books", "booking", "ted", "tea", "ten", "teen"]
    output = ["NOT existing in trie", "exists in trie"]

    tObj = Trie()

    # build a trie of dictionary
    for key in keys:
        tObj.insert(key)

    print("{} ---- {}".format("books", output[tObj.lookup("books")]))
    print("{} ---- {}".format("teatree", output[tObj.lookup("teatree")]))

if __name__ == "__main__":
    driver()