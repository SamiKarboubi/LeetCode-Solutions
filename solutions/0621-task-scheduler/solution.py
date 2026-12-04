from collections import Counter, deque
import heapq
class Solution:
    def leastInterval(self, tasks: list[str], n: int) -> int:
        dict_counter = Counter(tasks)
        heap = [-cnt for cnt in dict_counter.values()]
        heapq.heapify(heap)
        time = 0
        queue = deque()

        while heap or queue:
            time += 1
            if heap:
                cnt = 1 + heapq.heappop(heap)
                if cnt:
                    queue.append([cnt, time + n])
            if queue and queue[0][1] == time:
                heapq.heappush(heap, queue.popleft()[0])
        
        return time
