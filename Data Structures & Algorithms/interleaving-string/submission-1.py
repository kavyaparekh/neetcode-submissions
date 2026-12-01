class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        n, m = len(s1), len(s2)
        if n+m != len(s3):
            return False
        dp = [[-1]*m for _ in range(n)]
        def f(i, j):
            if i < 0:
                return s2[:j+1] == s3[:j+1]
            if j < 0:
                return s1[:i+1] == s3[:i+1]
            if dp[i][j] != -1:
                return dp[i][j]
            k = i + j + 1
            if s1[i] == s3[k] and f(i-1, j):
                dp[i][j] = True
                return dp[i][j]
            if s2[j] == s3[k] and f(i, j-1):
                dp[i][j] = True
                return dp[i][j]
            dp[i][j] = False
            return False
        
        return f(n-1, m-1)