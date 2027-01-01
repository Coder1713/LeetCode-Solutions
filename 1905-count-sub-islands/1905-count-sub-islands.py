class Solution:
    def countSubIslands(self, grid1: list[list[int]], grid2: list[list[int]]) -> int:
        m,n=len(grid2),len(grid2[0])
        count=0
        visited=set()
        def dfs(r,c):
            if r<0 or r>=m or c<0 or c>=n or grid2[r][c]==0 or ((r,c) in visited):
                return True
            visited.add((r,c))
            isSubisland=True
            if grid1[r][c]==0:
                isSubisland=False
            down=dfs(r+1,c)
            up=dfs(r-1,c)
            left=dfs(r,c-1)
            right=dfs(r,c+1)
            return isSubisland and down and up and left and right
        for r in range(m):
            for c in range(n):
                if grid2[r][c]==1 and ((r,c) not in visited):
                    if dfs(r,c):
                        count+=1
        return count


        
