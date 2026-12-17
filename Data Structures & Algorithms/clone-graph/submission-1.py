"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []

creating a deep copy presents two issues; duplication and uniqueness
if we simply keep iterating through neighbors, we will find ourselves potentially in a cycle. we should keep track of nodes visited using a set

constraints say no duplicate edges (1-2, 2-1) (1, 1) or loops
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        referenceMap = {} # old : new 

        def dfs(node):
            #if we have already seen this node, return the new copy
            if node in referenceMap:
                return referenceMap[node]

            #create new Node
            copy = Node(node.val)
            referenceMap[node] = copy
            #append neighbors (recurse if nei hasn't been seen)
            for nei in node.neighbors:
                copy.neighbors.append(dfs(nei))
            return copy

        return dfs(node) if node else None

    def cloneGraphStack(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None

        nodeRef = {} #old Node : new Node
        start = node 
        stack = [start] 
        visited = set()
        visited.add(start)

        while stack:
            node = stack.pop()
            nodeRef[node] = Node(val=node.val)

            for nei in node.neighbors:
                if nei not in visited:
                    stack.append(nei)

        for oldNode, newNode in nodeRef.items():
            for nei in oldNode.neighbors:
                newNei = nodeRef[nei]
                newNode.neighbors.append(newNei)

        return nodeRef[start] #o(V+E), iterative dfs o(V+)

        