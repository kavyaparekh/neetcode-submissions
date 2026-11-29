class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)
        dp = [-1] * (n)
        dp[0] = nums[0]
        if n==1:
            return dp[0]
        dp[1] = max(dp[0], nums[1])
        for i in range(2, n):
            pick = nums[i] + dp[i-2]
            not_pick = 0 + dp[i-1]
            dp[i] = max(pick, not_pick)

        return dp[n-1]
        
        