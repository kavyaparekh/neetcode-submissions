class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)
        dp = [-1] * (n)
        def f(n):
            if n == 0:
                dp[n] = nums[n]
                return dp[n]
            if n<0:
                return 0
            
            if dp[n] != -1:
                return dp[n]
            
            pick = nums[n] + f(n-2)
            not_pick = 0 + f(n-1)
            dp[n] = max(pick, not_pick)
            return dp[n]
        
        return f(n-1)