class Solution:
    def tribonacci(self, n: int) -> int:
        dp=[-1]*(n+1)
        
        for i in range(0,n+1):
            if i<=1:
                dp[i]=i
            elif i==2:
                dp[i]=1
            else:
                dp[i]=dp[i-1]+dp[i-2]+dp[i-3]
        return dp[n]