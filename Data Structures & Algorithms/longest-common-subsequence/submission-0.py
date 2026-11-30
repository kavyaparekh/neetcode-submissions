class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        n = len(text1)
        m = len(text2)
        dp = [[-1]*m for _ in range(n)]
        for i in range(n):
            for j in range(m):
                if text1[i] == text2[j]:
                    val = 0 if i-1 < 0 or j-1 < 0 else dp[i-1][j-1]
                    dp[i][j] = 1 + val
                else:
                    val1 = 0 if i-1 < 0 else dp[i-1][j]
                    val2 = 0 if j-1<0 else dp[i][j-1]
                    dp[i][j] = max(val1, val2)
        
        return dp[n-1][m-1]


        # def f(i, j):
        #     if i<0 or j<0:
        #         return 0
        #     if dp[i][j] != -1:
        #         return dp[i][j]
        #     if text1[i] == text2[j]:
        #         dp[i][j] = 1 + f(i-1, j-1)
        #         return dp[i][j]
        #     else:
        #         dp[i][j] = max(f(i-1, j), f(i, j-1))
        #         return dp[i][j] 

        # return f(n-1, m-1)