import heapq
class Solution:
    def openLock(self, deadends: list[str], target: str) -> int:
        deadends = set(deadends)
        if "0000" in deadends:
            return -1
        def h(lock):
            return sum(min(abs(int(a) - int(b)), 10 - abs(int(a) - int(b))) for a, b in zip(target, lock))
        g = {"0000" : 0}
        heap = [(h("0000"), 0, "0000")]
        while heap:
            f, d, lock = heapq.heappop(heap)
            if lock == target:
                return d
            if d > g[lock]:
                continue
            for i in range(4):
                l = int(lock[i])
                for delta in (1, -1):
                    nl = (l+delta) % 10
                    nlock = lock[:i] + str(nl) + lock[i+1:]
                    nd = d+1    
                    if nlock not in deadends and nd < g.get(nlock, float("inf")):
                        g[nlock] = nd
                        heapq.heappush(heap, (h(nlock) + nd, nd, nlock))

        return -1
