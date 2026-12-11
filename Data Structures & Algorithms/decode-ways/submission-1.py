'''
1. given string of numbers; decode by grouping digits and incrimenting result with possible mappings

#condition; cur number is in map: take
            take cur + left
            take cur + right

if we are iterating through array; we don't need to look back; 
    s[1] + s[1-1] == s[0] + s[0+1]

#for every i 
    try i -> continue
    try i + 1 -> if allowed; continue at i + 2?

    " 1 0 1 2 "     
      l
      r
      l r       10      
          l             l
          r     1         r 12
            l
            r   2

    #there are possible invalid combinations; 0101 ->. 0 groupings
    #leading 0s must be handled explicitly
    1 0 0 2 4 -> 0 is not led by char; but how do we tell and exit or dodge?
    if l == 0; exit
    if r == 0, l + 2 (we want to skip immediately)
'''
class Solution:
    def numDecodings(self, s: str) -> int:
        #cache
        memo = {}
        #recursive approach
        def dfs(i):
            #base case end of string
            if i == len(s): return 1
            #base case s[i] = 0; cant decode
            if s[i] == '0': return 0

            #check cache
            if i in memo: return memo[i]

            #choices at this position (1 or 2)
            #take 1 digit
            count = dfs(i+1)
            #take 2 digits (if in bounds, and num between 10-26)
            if i+1 < len(s) and 10<=int(s[i:i+2])<=26:
                count += dfs(i+2)
            
            #add result to cache
            memo[i] = count
            return count
        return dfs(0)

        # #FIRST ATTEMPT
        # # #build charMap for encoded nums to chars for fast lookup
        # # #for c in s; 
        # #     #if in charmap; try both left and right and if either are in map
        # #         #append res with grouping of digits transcribed to char
        # # charMap = [i for i in range(26)]
        # # res = 0

        # # #edge case checks
        # # if not s or s[0] == "0": return 0
        # # if len(s) == 1: return 1

        # # #build dp array (1 = possible combination)
        # # n = len(s)
        # # dp = [0] * n
        # # dp[0] = 1

        # # if s[1] != "0":
        # #     #if 2 digit combination smaller than 26: (two possible combos)
        # #     if 10<=int(s[0:2])<=26:
        # #         dp[1] = 2
        # #     else: #bigger than 26, eg 95, 34, 27 (only one possible combo)
        # #         dp[1] = 1
        # # else: #0, must skip 
        # #     if 10<=int(s[0:2])<=26: #check that in bounds
        # #         dp[1] = 1
        # #     else:
        # #         return 0 #not possible at all; '01'

        # # for i in range(2, n):
        # #     if s[i] != "0":
        # #         #if 2 digit combination smaller than 26: (two possible combos)
        # #         if 10<=int(s[i-1:i+2])<=26:
        # #             dp[i] = dp[i-1] + dp[i-2]
        # #         else: #bigger than 26, eg 95, 34, 27 (only one possible combo)
        # #             dp[i] = dp[i-1]
        # #     else: #0, must skip 
        # #         if 10<=int(s[i-1:i+2])<=26: #check that in bounds
        # #             dp[i] = 1
        # #         else:
        # #             return 0

        # # #cumulative sum; so return end of array
        # # return dp[-1]









        