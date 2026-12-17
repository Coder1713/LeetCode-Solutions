class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        n=len(coins)
        dp=[[-1]*(amount+1) for _ in range(n)]
        def solve(i,target):
            if target==0:
                return 0
            if i<0 or target<0:
                return float('inf')
            if dp[i][target]!=-1:
                return dp[i][target]
            pick=1+solve(i,target-coins[i])
            notpick=solve(i-1,target)
            dp[i][target]=min(pick,notpick)
            return dp[i][target]
        ans=solve(n-1,amount)
        if ans==float('inf'):
            return -1
        return ans