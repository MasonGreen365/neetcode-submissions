class Solution:
    def rob(self, nums: List[int]) -> int:
        # incorrect approach: mutually exclusive decisions where chosing to rob pushes us to the i+2 house
        # n = len(nums)
        # prev, cur = 0, 0

        # for i in range(1, n):
        #     prev, cur = cur, max(nums[i-1] + prev, nums[i]+ cur)

        # return cur

        prev, cur = 0, 0
        for num in nums:
            temp = max(num + prev, cur)
            prev = cur
            cur = temp

        return cur
        