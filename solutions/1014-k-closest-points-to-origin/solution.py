import heapq
class Solution:
    def kClosest(self, points: list[list[int]], k: int) -> list[list[int]]:
        def dto(x,y):
            return (x**2 + y**2)**0.5
        max_heap = []
        for x, y in points:
            dto_xy = -dto(x,y)
            if len(max_heap) < k:
                heapq.heappush(max_heap, (dto_xy,[x, y]))
            else:
                heapq.heappushpop(max_heap, (dto_xy, [x,y]))

        return [l for _, l in max_heap]

