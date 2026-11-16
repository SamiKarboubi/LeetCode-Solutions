from collections import deque
class Solution:
    def findCircleNum(self, isConnected: List[List[int]]) -> int:
        
        visited  = set()
        res = 0
        def dfs(i):
            stack = deque([i])
            while stack:
                i = stack.popleft()
                visited.add(i)
                for j in range(len(isConnected)):
                    if i != j and j not in visited and isConnected[i][j]:
                        stack.append(j)
                
        for i in range(len(isConnected)):
            if i not in visited:
                dfs(i)
                res += 1

        return res
                    
