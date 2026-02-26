from collections import deque
class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        if not prerequisites:
            return True
        indegree = [0]*numCourses
        adj = {}

        for prerequisite in prerequisites:
            if prerequisite[1] not in adj:
                adj[prerequisite[1]] = [prerequisite[0]]
                indegree[prerequisite[0]] += 1
            else:
                adj[prerequisite[1]].append(prerequisite[0])
                indegree[prerequisite[0]] += 1

        queue = deque([i for i, val in enumerate(indegree) if val == 0])
        compteur = 0
        while queue:
            prerequis = queue.popleft()
            compteur += 1
            for p in adj.get(prerequis, []):
                indegree[p] -= 1
                if indegree[p] == 0:
                    queue.append(p)
        return compteur == numCourses
        









        

        
        
            

        
