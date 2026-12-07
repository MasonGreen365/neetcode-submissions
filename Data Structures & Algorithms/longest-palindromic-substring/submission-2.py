class Solution:
    def longestPalindrome(self, s: str) -> str:
        #Odd: l = i, r = i
        #Even: l = i, r = i+1
        def match_expand(l, r, s):
            n = len(s)
            ret = (0,0)
            W = 0

            while l >= 0 and r < n and s[l] == s[r]:
                ret = (l, r)
                W = r-l+1
                l -= 1
                r += 1
            return ret, W

        n = len(s)
        if n == 0: return ''

        longest_length = 0
        longest_indicies = (0,0)

        for i in range(n):
            #Odd
            best_indicies, W = match_expand(i, i, s)
            if W > longest_length:
                longest_indicies, longest_length = best_indicies, W
            
            #Even
            best_indicies, W = match_expand(i, i+1, s)
            if W > longest_length:
                longest_indicies, longest_length = best_indicies, W

        start, end_inclusive = longest_indicies
        return s[start:(end_inclusive + 1)]

    # def longestPalindrome(self, s: str) -> str:
    #     def is_palindrome(substring):
    #         l, r = 0, len(substring) - 1

    #         while l < r:
    #             if substring[l] != substring[r]:
    #                 return False
    #             l += 1
    #             r -= 1
    #         return True

    
    #     longest_length, longest_substring = 0, ''
    #     n = len(s)
    #     for i in range(n):
    #         for j in range(i, n):
    #             substring = s[i:j+1]
    #             if is_palindrome(substring) and len(substring) > longest_length:
    #                 longest_length = len(substring)
    #                 longest_substring = substring

    #     return longest_substring

        
        