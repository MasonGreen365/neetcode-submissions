class Solution:
    def canJump(self, nums: List[int]) -> bool:
        #greedy ; o(n), o(1)
        n = len(nums)
        #target index to land on
        target = n-1

        #work backwards
        for i in range(target, -1, -1):
            #jump value derived from array
            max_jump = nums[i]
            #if jump value plus current index is at least target; move to i
            if i + max_jump >= target:
                target = i

        return target == 0



        #TopDOWN DP approach (memoizaiton) (studying)
        #o(n**2)
        '''
        n = len(nums)
        memo = {n-1:True}
        def can_reach(i):
            if i in memo:
                return True

            for jump in range(1, nums[i]+1):
                if can_reach(jump+i):
                    memo[i] = True
                    return True
            
            memo[i] = False
            return False

        return can_reach(0)
        '''
        