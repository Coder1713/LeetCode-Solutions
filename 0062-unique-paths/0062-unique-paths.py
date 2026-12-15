class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        dp={}
        def solve(r,c):
            if r<0 or c<0:
                return 0
            if r==0 and c==0:
                return 1
            if (r,c) in dp:
                return dp[(r,c)]
            left=solve(r,c-1)
            down=solve(r-1,c)
            dp[(r,c)]=left+down
            return dp[(r,c)]
        return solve(m-1,n-1)