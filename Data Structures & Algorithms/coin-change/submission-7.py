class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        dp = [float("INF")]* (amount+1)
        dp[0] = 0
        for i in range(1, amount+1):
            res = []
            for coin in coins:
                if i - coin < 0:
                    res.append(float("inf"))
                else:
                    res.append(dp[i - coin])
            dp[i] = 1 + min(res)
        print(dp)
        ans = dp[amount]
        return -1 if ans == float("inf") else ans
