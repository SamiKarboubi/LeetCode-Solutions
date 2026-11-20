class Solution:
    def rob(self, nums: list[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        def helper(numsh):
            n = len(numsh)
            if n == 1:
                return numsh[0]
            dp = [0] * n
            dp[-1], dp[-2] = numsh[-1], max(numsh[-1], numsh[-2])
            for i in range(n-3, -1, -1):
                dp[i] = max(numsh[i] + dp[i+2], dp[i+1])
            return max(dp)
        return max(helper(nums[1:]),helper(nums[:-1]))
