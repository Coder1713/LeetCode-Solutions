class Solution:
    def shortestCommonSupersequence(self, str1: str, str2: str) -> str:
        m,n=len(str1),len(str2)
        dp=[[-1]*(n+1) for i in range(m+1)]
        def solve(i,j):
            if i==m or j==n:
                return 0
            if dp[i][j]!=-1:
                return dp[i][j]
            if str1[i]==str2[j]:
                dp[i][j]=1+solve(i+1,j+1)
            else:
                skip1=solve(i+1,j)
                skip2=solve(i,j+1)
                dp[i][j]=max(skip1,skip2)
            return dp[i][j]
        solve(0,0)
        i,j=0,0
        ans=""
        while i<m and j<n:
            if str1[i]==str2[j]:
                ans+=str1[i]
                i+=1
                j+=1
            elif dp[i+1][j]>dp[i][j+1]:
                ans+=str1[i]
                i+=1
            else:
                ans+=str2[j]
                j+=1
        if i<=m:
            ans+=str1[i:]
        if j<=n:
            ans+=str2[j:]
        return ans

