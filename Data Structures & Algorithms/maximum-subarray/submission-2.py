class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        # Greedy
        maxSub, curSum = nums[0], 0
        for num in nums:
            if curSum < 0:
                curSum = 0
            curSum += num
            maxSub = max(maxSub, curSum)
        return maxSub

        ''' DP 
        if len(nums) == 1:
            return max(nums)

        dp = [0] * len(nums)
        dp[0] = nums[0]

        for i in range(1, len(nums)):
            dp[i] = max(nums[i], nums[i] + dp[i-1])

        return max(dp)
        '''