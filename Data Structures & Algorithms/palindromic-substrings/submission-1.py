'''
1. return num possible substrings that are palindromes:
    - palindrome can be 
        odd: aba
        even: baab
    - if we iterate through our array; we can check for BOTH
    conditions they are different criteria. 

2. brute force; for every char i, build substring from every other char j, pass to 
'isPalindrome' and if true incriment result. o(n^3)
2. two pointers; for matching criteria (odd/even) where s[l]==s[r], add to res and move pointers (while staying within bounds) o(n^2)
                odd: i, i                       even, i, i+1
example:    'a a a b a a b'                 'a a a b a a b'
             l                               l r                aa  
             r                a                l r              aa
               l                                   l - - r      baab
               r              a                      l r        aa
             l   r            aaa
                 l
                 r            a
                 l - b        aba
               l - - - r      aabaa
                    l
                    r         a
                      l
                      r       a

        
'''

class Solution:
    def countSubstrings(self, s: str) -> int:
        res = 0

        #iterate through every char and try odd/even palindrome
        for i in range(len(s)):
            #odd
            l, r = i, i
            #while in bounds and equal to eachother
            while l >= 0 and r < len(s) and s[l] == s[r]:
                res += 1
                l -= 1
                r += 1
            
            #even
            l, r = i, i+1
            while l >= 0 and r < len(s) and s[l] == s[r]:
                res += 1
                l -= 1
                r += 1

        return res













        