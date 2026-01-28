class Solution(object):
    def threeSum(self, nums):
        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        nums.sort()
        result=[]
        result1=[]
        for i in range(len(nums)):
            if i>0 and nums[i]==nums[i-1]:
                continue
            self.twoSum(nums,i,result)
        for item in result:
            if item not in result1:
                result1.append(item)
        return result1
    def twoSum(self,nums,i,result):
        pair={}
        for j in range(i+1,len(nums)):
            target=-nums[i]-nums[j]
            if target in pair:
                result.append([target,nums[i],nums[j]])
                while j+1<len(nums) and nums[j] == nums[j+1]:
                    j+=1
            pair[nums[j]]=j
            

               
                
            
            
