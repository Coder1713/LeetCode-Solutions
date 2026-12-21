class Solution:
    def maxProfit(self, prices: list[int], fee: int) -> int:
        n=len(prices)
        dp={}
        def solve(i,canbuy):
            if i>=n:
                return 0
            if (i,canbuy) in dp:
                return dp[(i,canbuy)]
            if canbuy==1:
                buy=-prices[i]+solve(i+1,0)
                skip=solve(i+1,1)
                profit=max(buy,skip)
            if canbuy==0:
                sell=prices[i]-fee+solve(i+1,1)
                skip=solve(i+1,0)
                profit=max(sell,skip)
            dp[(i,canbuy)]=profit
            return dp[(i,canbuy)]
        return solve(0,1)

                
