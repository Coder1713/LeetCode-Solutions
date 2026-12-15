class Solution:
    def minPathSum(self, grid: list[list[int]]) -> int:
        m,n=len(grid),len(grid[0])
        dp={}
        def solve(r,c):
            if r<0 or c<0:
                return float('inf')
            if r==0 and c==0:
                return grid[r][c]
            if (r,c) in dp:
                return dp[(r,c)]
            left=solve(r,c-1)
            up=solve(r-1,c)
            dp[(r,c)]=grid[r][c]+min(left,up)
            return dp[(r,c)]
        return solve(m-1,n-1)