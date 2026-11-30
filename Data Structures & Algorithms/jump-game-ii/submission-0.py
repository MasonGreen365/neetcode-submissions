class Solution:
    def jump(self, nums: List[int]) -> int:
        #different than jump game I;
        #we should track min number jumps to get to end
        smallestJumps = 0
        n = len(nums)
        end, far = 0, 0

        #consider farthest we can reach from current region (ALL possible jumps from our location)
        #far = farthest index we can go to; end = end of current region we are in

        #if we reach end; we have to jump again. 
        #we use max(far, i+nums[i]) because we are considering every element in array

        for i in range(n-1):
            far = max(far, i+nums[i])
            if i == end:
                smallestJumps += 1
                end = far

        return smallestJumps
        