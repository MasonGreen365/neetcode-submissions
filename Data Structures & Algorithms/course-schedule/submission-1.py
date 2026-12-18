'''
graph of connected nodes; can we take ALL courses? (no cycles)

to traverse GRAPH; think about NODES * EDGES
Nodes have 3 states in our DFS : 0, unvisited | 1, visiting | 2, visited
    in our DFS, if we jump to node that is 1; exit; cycle!
    if we see 2; we know we can report back as 2
    if we see 0, continue dfs

Track seen Nodes using graph Dict (default dict)
build dict of courses for reference lookup
build states array for state of each node

dfs:
    base cases (are we 1, 2?) if unvisited, check requirements before returning true
    states array allows us to mark/unmark while we traverse

for all courses, check dfs at that course (position i in num courses)
return true


'''
class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        g = defaultdict(list)
        courses = prerequisites

        #build dict
        for c, r in courses:
            g[c].append(r)

        #0, 1, 2 = unvisisted, visiting, visited
        states = [0] * numCourses

        def dfs(node):
            #base cases
            state = states[node]
            if state == 2: return True
            elif state == 1: return False

            #mark current node visiting before proceeding dfs
            states[node] = 1

            #dfs
            for req in g[node]:
                if not dfs(req): return False
            
            #unmark node
            states[node] = 2
            return True


        for i in range(numCourses):
            #if we find a cycle (1)
            if not dfs(i):
                return False

        return True
            



        