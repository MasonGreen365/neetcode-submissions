'''
    gas  [1,2,3,4]       
    cost [2,2,4,1]

start at max(gas)
    4,1 -> tank = 4
    1,2 -> tank = 4 - 1 + gas[0] = 4
    2,2 -> tank = 4 -2 + gas[1] = 4
    3,4 -> tank= 4 - 2 + gas[2] = 5

start at max and try to return to index (return false if tank = 0)

start at max(gas) but how to do so ?

'''


class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        if sum(gas) < sum(cost):
            return -1

        total = 0
        res = 0

        for i in range(len(gas) - 1):
            total += gas[i] - cost[i]
            if total < 0:
                total = 0
                res = i + 1

        return res
        