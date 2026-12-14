'''
return fewest number coins required to match amount given array of coin options
brute force would be to loop through each coin incriment and try all possible combinations of ther coins
dfs would be to choose to take coin or move on to next coin amound


decision tree DFS
        [1,2,3]
        take 1      take 2
        take 1      take 2

        we can take multiples of coins until we reach amount; or exceed it
        return valid paths and find the minimum

dp approach
        [] * range(amount)
        at every i in range; we can take a coin to get there?

        wrong; 0-12 (13 spaces) tell us at index i, we have x ways to get there
        we want to minimize coin count; so at 0 we have 0 ways to take coins
        at 1, we have 1 way. at 5, we have 1 way. at 6, we have 5+1 or 1+1.. (2 ways)


        amount: 12, coin= [1,5,10]
        [0,0,0,0,0,0,0,0,0,0,0,0,0,0]
        [1,2,3,4,5,6,7,8,9,10,11,12]


        try dp[coin[i]], dp[coin[i+1]], dp[coin[i+2]]
        start at 1, 5, 10
        try 1+1, 1+5, 1+10, 5+1, 5+5,  5+10, 10+1, 10+5, 10+10
            2+1, 6+5, 11+1, 6+1, 10+5, 15+10, 11+1, 15+5, 20+10
            3+1, 11+5, 12+1, 7+1, 15+5, 25+10, 12+1, 20+5, 30+10

        prune dp that exceed and return immediately ones that satisfy
        
'''


class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        #top down dp: memoization (o(coins amount))
        coins.sort()
        memo = {0:0} #base case included
        
        def min_coins(amt):
            if amt in memo:
                return memo[amt]
            minn = float("inf")

            for coin in coins:
                diff = amt - coin
                if diff < 0:
                    break
                minn = min(minn, 1 + min_coins(diff))

            memo[amt] = minn
            return minn

        result = min_coins(amount)

        if result < float("inf"): return result
        else: return -1

    def coinChangeBUDP(self, coins: List[int], amount: int) -> int:
        coins.sort()
        dp = [] * (amount + 1) #amount + 1 ways to make amount (0 included)

        for i in range(1, amount+1):
            minn = float("inf")

            for coin in coins:
                diff = i - coin
                if diff < 0: break

                minn = min(minn, dp[diff]+1)
            
            dp[i] = minn
        
        if dp[amount] < float("inf"): return dp[amount]
        else: return -1





        