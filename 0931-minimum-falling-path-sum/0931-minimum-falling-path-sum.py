class Solution:
    def minFallingPathSum(self, matrix: list[list[int]]) -> int:
        m,n=len(matrix),len(matrix[0])
        ans=[]
        dp={}
        def solve(r,c):
            if r==m:
                return 0
            if c<0 or c==n:
                return float('inf')
            if (r,c) in dp:
                return dp[(r,c)]
            dp[(r,c)]=matrix[r][c]+min(solve(r+1,c-1),solve(r+1,c),solve(r+1,c+1))
            return dp[(r,c)]
        for i in range(n):
            ans.append(solve(0,i))
        return min(ans)
