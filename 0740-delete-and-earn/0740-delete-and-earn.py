class Solution:
    def deleteAndEarn(self, nums: list[int]) -> int:
        maxn=max(nums)
        points=[0]*(maxn+1)
        for num in nums:
            points[num]+=num
        dp={}
        def solve(i):
            if i<0:
                return 0
            if i in dp:
                return dp[i]
            notpick=solve(i-1)
            pick=points[i]+solve(i-2)
            dp[i]=max(pick,notpick)
            return dp[i]
        return solve(maxn)
