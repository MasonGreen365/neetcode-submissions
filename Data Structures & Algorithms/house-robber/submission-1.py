class Solution:
    def rob(self, nums: List[int]) -> int:
        # incorrect approach: mutually exclusive decisions where chosing to rob pushes us to the i+2 house
        # n = len(nums)
        # prev, cur = 0, 0

        # for i in range(1, n):
        #     prev, cur = cur, max(nums[i-1] + prev, nums[i]+ cur)

        # return cur

        # prev, cur = 0, 0
        # for num in nums:
        #     temp = max(num + prev, cur)
        #     prev = cur
        #     cur = temp

        # return cur

        n = len(nums)
        if n == 1:
            return nums[0]
        if n == 2:
            return max(nums[0], nums[1])
        
        prev, cur = nums[0], max(nums[0], nums[1])
        for i in range(2, n):
            prev, cur = cur, max(nums[i] + prev, cur)
        return cur


        