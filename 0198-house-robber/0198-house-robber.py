class Solution:
    def rob(self, nums: List[int]) -> int:
        n=len(nums)
        dp={}
        def solve(i):
            if i<0:
                return 0
            if i in dp:
                return dp[i]
            skip=solve(i-1)
            pick=nums[i]+solve(i-2)
            dp[i]=max(pick,skip)
            return dp[i]
        return solve(n-1)