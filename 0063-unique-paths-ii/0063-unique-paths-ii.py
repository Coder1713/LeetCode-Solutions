class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: list[list[int]]) -> int:
        m,n=len(obstacleGrid),len(obstacleGrid[0])
        dp={}
        def solve(r,c):
            if r<0 or c<0 or obstacleGrid[r][c]==1:
                return 0
            if r==0 and c==0:
                return 1
            if (r,c) in dp:
                return dp[(r,c)]
            dp[(r,c)]=solve(r-1,c)+solve(r,c-1)
            return dp[(r,c)]
        return solve(m-1,n-1)
            