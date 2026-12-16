class Solution:
    def canPartition(self, nums: list[int]) -> bool:
        n=len(nums)
        total_sum=sum(nums)
        if total_sum%2!=0:
            return False
        partition_sum=total_sum//2
        dp = [[None] * (partition_sum + 1) for _ in range(n)]
        def solve(i,rem_sum):
            if rem_sum==0:
                return True
            if i==0:
                return nums[0]==rem_sum
            if dp[i][rem_sum] is not None:
                return dp[i][rem_sum]
            notpick=solve(i-1,rem_sum)
            pick=False
            if nums[i]<=rem_sum:
                pick=solve(i-1,rem_sum-nums[i])
            dp[i][rem_sum]=pick or notpick
            return dp[i][rem_sum]
        return solve(n-1,partition_sum)
