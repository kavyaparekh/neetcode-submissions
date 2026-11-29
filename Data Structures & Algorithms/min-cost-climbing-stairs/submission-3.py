class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        n = len(cost)
        dp = [-1]*(n+1)
        def f(n):
            if n<=1:
                dp[n] = cost[n]
                return dp[n]
            if dp[n]!=-1:
                return dp[n]

            L = f(n-1)
            R = f(n-2)
            if n == len(cost):
                dp[n] = min(L,R)
                return dp[n]
            else:
                dp[n] = cost[n]+min(L,R)
                return dp[n]
        
        return f(n)