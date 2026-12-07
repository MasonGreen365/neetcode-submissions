class Solution:
    def rob(self, nums: List[int]) -> int:
        if not nums: return 0
        if len(nums) == 1: return nums[0]

        #choose to rob 1st house (excludes last)
        # prev, cur = 0, 0
        # for n in nums[:-1]:
        #     temp = prev
        #     prev = max(n+cur,prev)
        #     cur = temp

        # #choose to rob 2nd house (includes last)
        # prev1, cur1 = 0, 0
        # for n in nums[1:]:
        #     temp = prev1
        #     prev1 = max(n+cur1, prev1)
        #     cur1 = temp

        def startPosition(x):
            prev1, cur1 = 0, 0
            for n in nums[x]:
                temp = prev1
                prev1 = max(n+cur1, prev1)
                cur1 = temp
            return prev1

        return max(startPosition(slice(1, None)), startPosition(slice(None, -1)))
        