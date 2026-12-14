'''
1. given array of nums; nums, find subarray (contiguous section) that has the largest product and return product
    -cannot sort; must find subarray
    -track max
    -sliding window?
    -dp (memo for repeated calcs.. or budp?)

brute force; for every i, multiply by rest of array and find max.
dp: create dp array and store product at position?
    index=len(nums)
    value=product of values so far

    nums = [2,4,-3,5]   nums = [-3,0,-2]
    [0,2,8,8,8]         [0,0,0,0]
    [0,1,2,3,4]         [0,1,2,3]

i did not consider that if we have negative numbers, they will become positive
if we outright ignore minimums (high negative products), we will skip over long subarrays [-2,1,3,4,5,-6] => max only = 60 | min tracker = 720

'''
class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        # dp = [] * (len(nums) + 1)
        # dp[0] = 0

        # for i in range(1, len(nums)):
        #     dp[i] = max(dp[i-1], nums[i]*dp[i-1])
        #dp works well here but must create second dp array for minimums
        #we also only care about curr and prev; so we can use variables instead.
        res = nums[0]
        curMin, curMax = 1, 1

        for num in nums:
            temp = curMax * num
            curMax = max(num*curMax, num*curMin, num) #must check all options
            curMin = min(temp, num*curMin, num) #curMax was updated so use temp
            res = max(res, curMax)
        return res
