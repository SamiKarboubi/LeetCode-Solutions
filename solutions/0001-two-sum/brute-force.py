class Solution(object):
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        list=[]
        for i in range(len(nums)):
            for j in range(len(nums)):
                if j!=i and nums[i]+nums[j]==target:
                    list.append(i)
                    list.append(j)
                    return list

