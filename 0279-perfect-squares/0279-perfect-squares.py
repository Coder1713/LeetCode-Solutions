class Solution:
    def numSquares(self, n: int) -> int:
        m=int(sqrt(n))
        dp=[[-1]*(n+1) for _ in range(m+1)]
        def solve(i,target):
            if i==0 or target<0:
                return float('inf')
            if target==0:
                return 0
            if dp[i][target]!=-1:
                return dp[i][target]
            pick=1+solve(i,target-(i*i))
            notpick=solve(i-1,target)
            dp[i][target]=min(pick,notpick)
            return dp[i][target]
        return solve(m,n)