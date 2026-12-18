class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        #trackers
        nodeGraph = defaultdict(list)
        for node1, node2 in edges:
            nodeGraph[node1].append(node2)
            nodeGraph[node2].append(node1)
        visited = set()

        #dfs
        def dfs(node):
            visited.add(node)
            for nei in nodeGraph[node]:
                if nei not in visited:
                    dfs(nei)
            
        res = 0
        #loop; we will dfs and add all to i; then move to new group 
        #we know new group because visited is less than total edges
        for i in range(n):
            if i not in visited:
                dfs(i)
                res += 1
        return res