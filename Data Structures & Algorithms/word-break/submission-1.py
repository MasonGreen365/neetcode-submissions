'''
1. given string s return true if s can be reproduced using substrings in wordDict

bruteforce; try every word in wordDict to push through s (multiple loops)
dp; we try recursively each word if its allowed; working down the string and returning true if we make it to the end
len s (s = neetcode)
[a p p l e p e n a p p l e]     apple, pen, ape
 a -> could be apple or ape
 a p    could be either
 a p p  -> apple
           p -> pen
                 a -> apple/ape
                 ap -> either
                 app -> finish string?

what does creating a dp array serve here?
value = num words that can make this char
index = position of string

for i in range(len(s)):
    #base case, reach end
    if i == len(s): return true
'''


class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        #create dp array (T/F if we can start with word from index)
        dp = [False] * (len(s) + 1) #position outside array is base case; we complete string
        dp[len(s)] = True

        for i in range(len(s) - 1, -1, -1):
            for word in wordDict:
                if (i + len(word)) <= len(s) and s[i:i+len(word)] == word:
                    dp[i] = dp[i+len(word)]
                if dp[i]:
                    break

        return dp[0]




    def wordBreak1(self, s: str, wordDict: List[str]) -> bool:
        #create set for fast lookup
        d = set(wordDict)
        n = len(s)

        #start; our position in s
        #s, string
        #d, dictionary
        #n length
        def dfs(start, s, d, n):
            if start >= n:
                return True #end of word

            for i in range(start, n):
                if s[start:i+1] in d:
                    if dfs(i+1, s, d, n):
                        return True

            return False

        return dfs(0, s, d, n)
        # #dp function
        # n = len(s)
        # #dp for string where we fill in answers?
        # dp = [] * (n)

        # def dp(i):
        #     #base case, we are at end of array and char matches
        #     if i == n and dp[i] == s[i]:
        #         return True
        #     #case, chars dont match
        #     if s[i] != dp[i]:
        #         return False

        #     for word in wordDict:
        #         if s[i] == word[i]:
        #             return dp[i+1]










        