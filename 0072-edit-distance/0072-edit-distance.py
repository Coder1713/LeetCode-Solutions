class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        m=len(word1)
        n=len(word2)
        dp=[[-1]*n for i in range(m)]
        def solve(i,j):
            if i==m:
                return n-j
            if j==n:
                return m-i
            if dp[i][j]!=-1:
                return dp[i][j]
            if word1[i]==word2[j]:
                return solve(i+1,j+1)
            else:
                ins=1+solve(i,j+1)
                dele=1+solve(i+1,j)
                replace=1+solve(i+1,j+1)
                dp[i][j]=min(ins,dele,replace)
            return dp[i][j]
        return solve(0,0)