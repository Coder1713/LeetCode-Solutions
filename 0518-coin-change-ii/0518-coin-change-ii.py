class Solution:
    def change(self, amount: int, coins: list[int]) -> int:
        n=len(coins)
        dp=[[-1]*(amount+1) for _ in range(n)]
        def solve(i,target):
            if i<0:
                if target!=0:
                    return 0
                else:
                    return 1
            if target<0:
                return 0
            if dp[i][target]!=-1:
                return dp[i][target]
            pick=solve(i,target-coins[i])
            notpick=solve(i-1,target)
            dp[i][target]=pick+notpick
            return dp[i][target]
        return solve(n-1,amount)