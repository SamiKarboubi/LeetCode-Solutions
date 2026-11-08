from collections import deque 
class Solution:
    def maxScore(self, cardPoints: list[int], k: int) -> int:
        n = len(cardPoints)
        if n == k:
            return sum(cardPoints)
        l_side, r_side = deque(cardPoints[:k]), deque(cardPoints[::-1][:k])
        l_score, r_score = sum(l_side), sum(r_side)
        final_score = 0
        while k > 0:
            if l_score > r_score:
                current_score = l_side.popleft()
                final_score += current_score
                l_score -= current_score
                r_score -= r_side.pop()
            else:
                current_score = r_side.popleft()
                final_score += current_score
                r_score -= current_score
                l_score -= l_side.pop()
            k -= 1
        return final_score
