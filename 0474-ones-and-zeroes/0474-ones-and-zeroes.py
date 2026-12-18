class Solution:
    def findMaxForm(self, strs: list[str], m: int, n: int) -> int:
        a=len(strs)
        dp=[[[-1]*(n+1)for _ in range(m+1)]for _ in range(a)]
        def solve(i,rem_zeroes,rem_ones):
            if rem_zeroes==0 and rem_ones==0:
                return 0
            if i<0:
                return 0
            if dp[i][rem_zeroes][rem_ones]!=-1:
                return dp[i][rem_zeroes][rem_ones]
            zero=strs[i].count('0')
            one=strs[i].count('1')
            notpick=solve(i-1,rem_zeroes,rem_ones)
            pick=float('-inf')
            if zero<=rem_zeroes and one<=rem_ones:
                pick=1+solve(i-1,rem_zeroes-zero,rem_ones-one)
            dp[i][rem_zeroes][rem_ones]=max(pick,notpick)
            return dp[i][rem_zeroes][rem_ones]
        return solve(a-1,m,n)