'''
1. given string s, must return if it has matching (), where a single * can replace (, or ).
# brute force: comparison where we go through checking for all valid pairs and then reduce * into their correspondng pairs. maybe have count to check if balanced?
# greedy: initialize two pointers where we force * to be the missing ( or ) and if it is not there, we return false.
    - not correct approach:
    instead, since we have wildcard; we have range of possible choices between ALWAYS choosing close parenthesis with wildcards, or ALWAYS opening new ones.
    if we find that leftMin == 0, we know that we can balance our string using wildcards.

'''

class Solution:
    def checkValidString(self, s: str) -> bool:
        # counter doesnt work because it doesnt account for position requirement
        #where ( must occur before )
        # counts = Counter(s)
        # while counts["("] != counts[")"]:
        #     if counts["("] < counts[")"] and counts["*"] > 0:
        #         counts["("] += 1
        #         counts["*"] -= 1
        #     elif counts[")"] < counts["("] and counts["*"] > 0:
        #         counts[")"] += 1
        #         counts["*"] -= 1
        #     if counts["("] != counts[")"] and counts["*"] == 0:
        #         return False

        # return True

        leftMin, leftMax = 0, 0

        for c in s:
            if c == "(":
                leftMin, leftMax = leftMin +1, leftMax +1
            elif c == ")":
                leftMin, leftMax = leftMin -1, leftMax -1
            else:
                leftMin, leftMax = leftMin -1, leftMax +1
            if leftMax < 0:
                return False
            if leftMin < 0:
                leftMin = 0
        return leftMin == 0
                
            

        