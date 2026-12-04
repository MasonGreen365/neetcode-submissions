"""
1. string s of lowercase alphabet -> turn into max substrings where 
each letter ONLY appears in one substring
'xyz' -> 'x', 'y', 'z'
'xyxxz' -> 'xyxx', 'z'
'xyzavtx' - > xyzavtx

brute force: for every char iterate through entire array to check for another char of same; redo for each new char
greedy: take longest substring using Counter() and then move ahead to next substring.
"""

class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        #attempted to use counter object; creates additional ds without much utility
        lastIndex = {}
        for i, c in enumerate(s):
            lastIndex[c] = i
        
        res = []
        size = end = 0
        for i, c in enumerate(s):
            size += 1
            end = max(end, lastIndex[c])

            if i == end:
                res.append(size)
                size = 0

        return res
            



        