class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        n=len(nums)
        dp=[-1]*n
        def solve(i):
            if i==0:
                return 1
            if dp[i]!=-1:
                return dp[i]
            dp[i]=1
            for j in range(i):
                if nums[j]<nums[i]:
                    dp[i]=max(dp[i],solve(j)+1)
            return dp[i]
        return max(solve(i) for i in range(n))

