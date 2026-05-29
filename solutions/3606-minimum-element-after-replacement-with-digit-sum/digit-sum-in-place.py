class Solution:
    def minElement(self, nums: List[int]) -> int:
        
        for i in range(len(nums)):
            st = 0
            for c in str(nums[i]):
                st += int(c)
            nums[i] = st

        return min(nums)
        
