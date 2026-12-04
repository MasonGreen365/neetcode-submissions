class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        x = y = z = False
        for t in triplets:
            x |= (t[0] == target[0] and t[1] <= target[1] and t[2] <= target[2])
            y |= (t[1] == target[1] and t[0] <= target[0] and t[2] <= target[2])
            z |= (t[2] == target[2] and t[0] <= target[0] and t[1] <= target[1])
            if x and y and z:
                return True

        return False
        # res = [0,0,0]
        # #we could call .sort() on three arrays, a,b,c composed from triplets
        # #then for every array see value is inside;
        # #return false if any are not
        # a,b,c = [t[0] for t in triplets],[t[1] for t in triplets],[t[2] for t in triplets]
        # a.sort()
        # b.sort()
        # c.sort()

        # def checkMax(values,target):
        #     if target in values:
        #         return True

        # for v, t in zip([a,b,c], target):
        #     if not checkMax(v,t):
        #         return False
        
        # return True
        # #this attempt asssumes we take max of everyhting; we want to see if 
        #some possible combination will create target value.
        # res = [0,0,0]
        # for tri in triplets:
        #     print(res, tri)
        #     for i in (range(3)):
        #         res[i] = max(res[i], tri[i])
        #         print(res)


        # if res == target:
        #     return True
        # else:
        #     return False
        