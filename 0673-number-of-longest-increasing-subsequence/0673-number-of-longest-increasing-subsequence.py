class Solution:
    def findNumberOfLIS(self, nums: List[int]) -> int:
        n=len(nums)
        count=[1]*n
        
        dp=[1]*n
        for i in range(1,n):
            for j in range(0,i):
                if(nums[j]<nums[i]):
                    if dp[j]+1>dp[i]:
                        dp[i]=dp[j]+1
                        count[i]=count[j]
                    elif dp[j]+1==dp[i]:
                        count[i]+=count[j]
        max_len=max(dp)
        ans=0
        for i in range(n):
            if dp[i]==max_len:
                ans+=count[i]
        return ans
    
                

        
