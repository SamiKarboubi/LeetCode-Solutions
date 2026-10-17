class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        
        hash_table = {}
        for num in nums:
            hash_table[num] = hash_table.get(num,0) + 1
        
        return [key for key,val in sorted(list(hash_table.items()), key=lambda x:x[1],reverse=True)[:k]]



        
         
