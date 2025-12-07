"""
NLP Exercises from Coding Interview Companion for AI and Deep Learning on Udemy
"""

import re

# NLP Dictionary - Code Walkthrough
def t9dictionary():
    with open("ngrams10k.txt") as f:
        vocab = [phrase.split()[0] for phrase in f.read().splitlines()]

    print([w for w in vocab if re.search("^[ghi][mno][jlk][def]$", w)])

# NLP Text Manipulation Algorithm (I) - Code Walkthrough
def editDistance(str1, str2, m, n):
    dp = [[0 for _ in range(n + 1)] for _ in range(m + 1)]

    # for every character in str1 and str2, mark cost based on comparison
    for i in range(m + 1):
        for j in range(n + 1):
            # fill top row and left column with respective row/col index numbers
            if i == 0:
                dp[i][j] = j
            elif j == 0:
                dp[i][j] = i
            # if match found, update dp table with diagonal entry
            elif str1[i - 1] == str2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1]
            # here we compute the cost for three operations as insert, delete
            # and modify by taking min of up, down and diagonal values on dp table
            # incremented by cost = 1
            else:
                dp[i][j] = min(dp[i][j - 1], dp[i - 1][j], dp[i - 1][j - 1]) + 1

    return dp[m][n]

if __name__ == "__main__":
    str1 = "nay"
    str2 = "sunday"
    dist = editDistance(str1, str2, len(str1), len(str2))
    print("edit distance of strings are: \n", dist)