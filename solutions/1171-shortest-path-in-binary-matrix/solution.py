import heapq
class Solution:
    def shortestPathBinaryMatrix(self, grid: list[list[int]]) -> int:
        n = len(grid)
        if grid[0][0] == 1 or grid[n-1][n-1] == 1:
            return - 1
        def h(x, y):
            return max(n-1-x, n-1-y)
        g = {(0, 0) : 1}
        heap = [(1 + h(0, 0), 1, 0, 0)]
        while heap:
            f, d, x, y = heapq.heappop(heap)
            if d > g[(x, y)]:
                continue
            if (x, y) == (n-1, n-1):
                return d
            for dx in (-1, 0, 1):
                for dy in (-1, 0, 1):
                    nx, ny = x + dx, y + dy
                    if 0 <= nx < n and 0 <= ny < n and grid[nx][ny] == 0:
                        nd = d + 1
                        if nd < g.get((nx, ny), float('inf')):
                            g[(nx, ny)] = nd
                            heapq.heappush(heap, (nd + h(nx, ny), nd, nx, ny))

        return -1
