class Solution:
    def rob(self, nums: List[int]) -> int:
        n=len(nums)
        if n==1:
            return nums[0]
        def solve(arr:List[int]):
            dp={}
            def helper(i):
                if i<0:
                    return 0
                if i in dp:
                    return dp[i]
                notpick=helper(i-1)
                pick=arr[i]+helper(i-2)
                dp[i]=max(pick,notpick)
                return dp[i]
            return helper(len(arr)-1)
        if n>1:
            case1=solve(nums[0:n-1])
            case2=solve(nums[1:n])
        return max(case1,case2)
        
        
        

