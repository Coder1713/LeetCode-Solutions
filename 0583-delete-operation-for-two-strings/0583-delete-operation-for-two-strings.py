class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        m=len(word1)
        n=len(word2)
        dp=[[-1]*(n)for _ in range(m)]
        def solve(i,j):
            if i==m or j==n:
                return 0
            if dp[i][j]!=-1:
                return dp[i][j]
            if word1[i]==word2[j]:
                dp[i][j]=1+solve(i+1,j+1)
            else:
                skip1=solve(i+1,j)
                skip2=solve(i,j+1)
                dp[i][j]=max(skip1,skip2)
            return dp[i][j]
        return (m+n-2*(solve(0,0)))