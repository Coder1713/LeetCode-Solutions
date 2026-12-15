class Solution:
    def minScoreTriangulation(self, values: list[int]) -> int:
        dp={}
        def solve(i,j):
            if j-i<2:
                return 0
            if (i,j) in dp:
                return dp[(i,j)]
            result=float('inf')
            for k in range(i+1,j):
                score=(values[i]*values[k]*values[j])+solve(i,k)+solve(k,j)
                result=min(result,score)
            dp[(i,j)]=result
            return dp[(i,j)]
        return solve(0,len(values)-1)
        