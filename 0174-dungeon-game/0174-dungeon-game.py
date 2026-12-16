class Solution:
    def calculateMinimumHP(self, dungeon: list[list[int]]) -> int:
        m,n=len(dungeon),len(dungeon[0])
        dp={}
        def solve(r,c):
            if r==m or c==n:
                return float('inf')
            if r==m-1 and c==n-1:
                return max(1,1-dungeon[r][c])
            if (r,c) in dp:
                return dp[(r,c)]
            right=solve(r,c+1)
            down=solve(r+1,c)
            dp[(r,c)]=max(1,min(right,down)-dungeon[r][c])
            return dp[(r,c)]
        return solve(0,0)