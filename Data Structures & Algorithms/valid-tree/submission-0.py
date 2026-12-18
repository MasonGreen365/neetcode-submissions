'''
getting confused on num nodes, and num edges. 
if we have more edges than nodes, can we assume a cycle exists?
conditions for valid graph:
    all nodes are connected
    no cycles present

connections are bi-directional, bulid adjacency list accordingly
use a visited set
'''

class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if len(edges) > (n-1): return False

        adj = [[] for i in range(n)]
        for n1, n2 in edges:
            adj[n1].append(n2)
            adj[n2].append(n1)

        visited = set()
        def dfs(node, prev):
            if node in visited:
                return False
            
            visited.add(node)
            for nei in adj[node]:
                if nei == prev:
                    continue
                if not dfs(nei,node):
                    return False
            return True

        return dfs(0,-1) and len(visited) == n


        