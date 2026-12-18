class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        g = defaultdict(list)
        courses = prerequisites
        for c, r in courses:
            g[c].append(r)

        #append numCourses-1 as base case?

        res = []
        states = [0] * numCourses

        def dfs(node) -> bool:
            state = states[node]
            if state == 2:
                return True
            elif state == 1: return False

            states[node] = 1

            for nei in g[node]:
                if not dfs(nei): return False

            states[node] = 2
            res.append(node)
            return True

        for i in range(numCourses):
            if not dfs(i): return []

        return res
            
        