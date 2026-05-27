class Solution:
    def numberOfSpecialChars(self, word: str) -> int:
        
        hashmap = {}

        for c in word:
            c_is_lower = c.islower()
            c_is_upper = c.isupper()
            c_lower = c.lower()

            if c_is_lower and c in hashmap and hashmap[c] > 1:
                hashmap[c] = 0
            if c_is_upper and c_lower not in hashmap:
                hashmap[c_lower] = 0
            if c_lower in hashmap and c_is_upper and hashmap[c_lower] == 1:
                hashmap[c_lower] += 1
            if c_is_lower and c not in hashmap:
                hashmap[c] = 1
            
        counter = sum( 1 for v in hashmap.values() if v  > 1)

        return counter
