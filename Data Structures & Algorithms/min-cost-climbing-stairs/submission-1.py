class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        # if len(cost) == 1:
        #     return cost[0]
        # elif len(cost) == 2:
        #     return min(cost[0], cost[1])

        # prev = cost[0]
        # cur = cost[1]
        # total = 0

        # for i in range(2, len(cost) - 1):
        #     total += cost[i] + min(prev, cur)
        #     prev = cost[i]
        #     cur = cost[i+1]

        # return total

        n = len(cost)
        dp = [0] * (n+1)
        for i in range(2, n+1):
            dp[i] = min((dp[i-2] + cost[i-2]), dp[i-1] + cost[i-1])
        return dp[-1]
            
        def dpConstantSpace(cost):
            n = len(cost)
            prev, cur = 0,0

            for i in range(2, n+1):
                prev, cur = cur, min(cost[i-2] + cost[i-2], cost[i-1] + cost[i-1])

            return cur


