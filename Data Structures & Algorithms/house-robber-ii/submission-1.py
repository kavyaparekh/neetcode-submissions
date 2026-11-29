class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]

        def HR1(nums):
            n  = len(nums)
            dp = [-1]*n
            dp[0] = nums[0]
            if n==1:
                return dp[0]
            
            dp[1] = max(nums[0], nums[1])
            for i in range(2, n):
                pick = nums[i] + dp[i-2]
                not_pick = 0 + dp[i-1]
                
                dp[i] = max(pick, not_pick)
            
            return dp[n-1]
        
        h1 = HR1(nums[:-1])
        h2 = HR1(nums[1:])

        return max(h1, h2)
