class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        n = len(cost)
        dp = [-1]*(n+1)
        dp[0] = cost[0]
        dp[1] = cost[1]
        for i in range(2, n+1):
            if i == n:
                val = 0
            else:
                val = cost[i]
            dp[i] = val + min(dp[i-1], dp[i-2])
        print(dp)  
        return dp[n]

        # def f(n):
        #     if n<=1:
        #         dp[n] = cost[n]
        #         return dp[n]
        #     if dp[n]!=-1:
        #         return dp[n]

        #     L = f(n-1)
        #     R = f(n-2)
        #     if n == len(cost):
        #         dp[n] = min(L,R)
        #         return dp[n]
        #     else:
        #         dp[n] = cost[n]+min(L,R)
        #         return dp[n]
        
        # return f(n)