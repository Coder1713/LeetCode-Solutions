class Solution:
    def longestPalindromeSubseq(self, s: str) -> int:
        reverse=s[::-1]
        m=len(s)
        dp=[[-1]*(m) for _ in range(m)]
        def solve(i,j):
            if i==m or j==m:
                return 0
            if dp[i][j]!=-1:
                return dp[i][j]
            if s[i]==reverse[j]:
                dp[i][j]=1+solve(i+1,j+1)
            else:
                skip1=solve(i+1,j)
                skip2=solve(i,j+1)
                dp[i][j]=max(skip1,skip2)
            return dp[i][j]
        return solve(0,0)        
