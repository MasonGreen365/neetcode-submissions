'''
decision tree
to include | to skip
want to build longest substring strictly increasing

subproblem: subsrting up until point will be max subsrting
 1, 3, 6, 7, 9, 2, 4]
[1, 1, 1, 1, 1, 1, 1] start condition
 1, 2, 3, 4, 5, 1, 2]

'''


class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        n = len(nums)
        dp = [1] * n

        for i in range(1, n):
            for j in range(i):
                if nums[i] > nums[j]:
                    dp[i] = max(dp[i], dp[j] + 1)

        return max(dp)
        