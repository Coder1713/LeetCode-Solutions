class Solution:
    def findTargetSumWays(self, nums: list[int], target: int) -> int:
        n = len(nums)
        total = sum(nums)

        if abs(target) > total:
            return 0

        dp = [[-1] * (2 * total + 1) for _ in range(n)]

        def solve(i, rem_sum):
            if i < 0:
                if rem_sum == 0:
                    return 1
                else:
                    return 0

            if dp[i][rem_sum + total-target] != -1:
                return dp[i][rem_sum + total-target]

            plus = solve(i-1, rem_sum-nums[i])
            minus = solve(i-1, rem_sum+nums[i])

            dp[i][rem_sum + total-target] = plus + minus
            return dp[i][rem_sum + total-target]

        return solve(n-1, target)