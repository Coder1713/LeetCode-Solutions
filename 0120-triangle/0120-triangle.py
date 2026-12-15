class Solution:
    def minimumTotal(self, triangle: list[list[int]]) -> int:
        m=len(triangle)
        dp={}
        def solve(r,i):
            if i>r:
                return float('inf')
            if r>=m:
                return 0
            if (r,i) in dp:
                return dp[(r,i)]
            dp[(r,i)]=triangle[r][i]+min(solve(r+1,i),solve(r+1,i+1))
            return dp[(r,i)]
        return solve(0,0)
        
