class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        dp = [-1] * (amount+1)
        def f(amount):
            if amount == 0:
                return 0
            if dp[amount]!=-1:
                return dp[amount]
            res = []
            
            for coin in coins:
                if amount - coin < 0:
                    res.append(float("inf"))
                else:
                    res.append(f(amount - coin))
            dp[amount] = 1 + min(res)
            return dp[amount]
        
        ans = f(amount)
        return -1 if ans == float("inf") else ans
