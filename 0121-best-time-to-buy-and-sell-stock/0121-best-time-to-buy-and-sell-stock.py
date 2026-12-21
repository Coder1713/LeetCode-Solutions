class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n=len(prices)
        dp={}
        def solve(i,canbuy,cap):
            if i==n or cap==0:
                return 0
            if (i,canbuy,cap) in dp:
                return dp[(i,canbuy,cap)]
            if canbuy==1:
                buy=-prices[i]+solve(i+1,0,cap)
                skip=solve(i+1,1,cap)
                profit=max(buy,skip)
            if canbuy==0:
                sell=prices[i]+solve(i+1,1,cap-1)
                skip=solve(i+1,0,cap)
                profit=max(sell,skip)
            dp[(i,canbuy,cap)]=profit
            return dp[(i,canbuy,cap)]
        return solve(0,1,1)
            