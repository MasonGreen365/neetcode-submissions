'''
given nums array; partition into 2 subsets where sum equals eachother
sum(nums) / 2  = target for each partition 
if we can't find target, we know its impossible to create partition
this allows us to look for one segment at a time instead of both at the same time
decision tree: choose i or leave it
recurrence relationship; when we meet target
optimizations possible 


[1, 2, 3, 4]  sum(nums) = 10 - > parition target. = 5
we know partition can be len(nums) - 1 (min 1 element, max len(nums)-1)
[1, 3, 4, 5] - we find 5 is target; return 

dfs (choice tree, take or leave curr num)
    #base case; we are out of bounds
    #base case; we pass target (subtotal is greater than target)
    #choice; we take nums[i]
    #choice; we skip nums[i]

dfs function should return bool so that we can identify valid subcombinations
we dont care about them specifically; we want to know if its possible.
'''
class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        if sum(nums) % 2: return False #odd val is impossible
        target = sum(nums) // 2 #bind to int

        #we create dp array of unique totals; want to find target
        dp = set()
        dp.add(0) #base case; we have 0

        #calculate running total see if we find target
        for i in range(len(nums) -1, -1, -1):
            nextdp = set()
            for t in dp:
                #base case check
                if (t+nums[i]) == target:
                    return True
                #add both take and not take
                nextdp.add(t+nums[i])
                nextdp.add(t)
            #update dp
            dp = nextdp
        return False


    def canPartitionRecursion(self, nums: List[int]) -> bool:
        if sum(nums) % 2: return False #odd totals impossible
        target = sum(nums) // 2 #int division 

        def dfs(i, target):
            #base case, index out of bounds
            #return whether or not we meet target
            if i >= len(nums):
                return target == 0
            #if we go negative at any point, exit
            if target < 0:
                return False
            
            #choices (take or leave)
            return dfs(i+1, target - nums[i]) or dfs(i+1, target)

        return dfs(0, target)


        