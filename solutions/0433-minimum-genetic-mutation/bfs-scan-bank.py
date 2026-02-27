from collections import deque

class Solution:
    def minMutation(self, startGene: str, endGene: str, bank: List[str]) -> int:

        def une_seule_diff(s1, s2):
            return sum(a != b for a, b in zip(s1, s2)) == 1

        visited = set()
        i = 0
        queue = deque([(startGene,i)])
        while queue:
            node,i = queue.popleft()
            visited.add(node)
            for gene in bank:
                if gene not in visited and une_seule_diff(node,gene):
                    if gene == endGene:
                        return i+1
                    queue.append((gene,i+1))
        return -1
            
